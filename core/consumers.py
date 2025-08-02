import json
import logging
from asgiref.sync import sync_to_async
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from channels.auth import get_user

from .models import SenderModel, ReceiverModel, ChatModel, ChatKeyModel
from django.contrib.auth import get_user_model
from django.core.exceptions import ObjectDoesNotExist

CustomUser = get_user_model()

logger = logging.getLogger(__name__)

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        try:
            # Get authenticated user1
            user1 = await get_user(self.scope)
            if not user1.is_authenticated:
                await self.close()
                return

            # Get user2 from URL params
            user2_pk = self.scope['url_route']['kwargs']['user2_pk']
            user2 = await self.get_usermodel(pk=user2_pk)
            
            if not user2:
                await self.close()
                return

            # Get sender & receiver models (Handle missing profiles)
            self.user1_sender = await self.get_sendermodel(user=user1)
            self.user2_receiver = await self.get_receivermodel(user=user2)

            if not self.user1_sender or not self.user2_receiver:
                logger.error("Sender or Receiver profile missing.")
                await self.close()
                return

            # Create unique chat room key
            usernames = sorted([user1.get_username(), user2.get_username()])
            chatkey = await self.get_chatkey(usernames)
            if not chatkey:
                logger.error("ChatKey not found.")
                await self.close()
                return

            self.room_name = f'chat_room_{chatkey.key}'

            # Add user to chat room
            await self.channel_layer.group_add(self.room_name, self.channel_name)

            # Accept connection
            await self.accept()

        except Exception as e:
            logger.error(f"Error in connect: {str(e)}")
            await self.close()

    async def disconnect(self, close_code):
        """Remove user from chat group"""
        await self.channel_layer.group_discard(self.room_name, self.channel_name)

    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
            message_text = data.get("message")

            if not message_text:
                return  # Ignore empty messages

            # Save chat message
            chatmodel = await self.create_chatmodel(
                sender=self.user1_sender,
                receiver=self.user2_receiver,
                text=message_text
            )

            if not chatmodel:
                return

            # Format chat log
            log = f'{chatmodel.log.date()} - {str(chatmodel.log.time())[:8]}'
            chat_data = {
                'sender_username': self.user1_sender.user.username,
                'receiver_username': self.user2_receiver.user.username,
                'text': chatmodel.text,
                'log': log
            }

            # Send message to room
            await self.channel_layer.group_send(
                self.room_name,
                {'type': 'send.message', 'chatmodel': chat_data}
            )

        except json.JSONDecodeError:
            logger.error("Invalid JSON received.")
        except Exception as e:
            logger.error(f"Error in receive: {str(e)}")

    async def send_message(self, event):
        """Send message to WebSocket"""
        await self.send(text_data=json.dumps({'chatmodel': event['chatmodel']}))

    # Database Queries
    @database_sync_to_async
    def get_usermodel(self, **kwargs):
        try:
            return CustomUser.objects.get(**kwargs)
        except ObjectDoesNotExist:
            return None

    @database_sync_to_async
    def get_receivermodel(self, **kwargs):
        try:
            return ReceiverModel.objects.get(**kwargs)
        except ObjectDoesNotExist:
            return None

    @database_sync_to_async
    def get_sendermodel(self, **kwargs):
        try:
            return SenderModel.objects.get(**kwargs)
        except ObjectDoesNotExist:
            return None

    @database_sync_to_async
    def get_chatkey(self, usernames):
        try:
            return ChatKeyModel.get_by_usernames(usernames)
        except ObjectDoesNotExist:
            return None

    @database_sync_to_async
    def create_chatmodel(self, **kwargs):
        return ChatModel.objects.create(**kwargs)
