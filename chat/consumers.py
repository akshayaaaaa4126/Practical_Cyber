from channels.generic.websocket import AsyncWebsocketConsumer
import json

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Get the two user IDs from the URL
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'chat_{self.room_name}'

        # Verify that the user is one of the two users in the room
        user1_id, user2_id = sorted(self.room_name.split('_'))
        current_user_id = str(self.scope['user'].id)

        if current_user_id not in [user1_id, user2_id]:
            await self.close()
            return

        # Join the room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        # Leave the room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message = text_data_json['message']

        # Save the message to the database
        await self.save_message(message)

        # Send the message to the room group
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message
            }
        )

    async def chat_message(self, event):
        message = event['message']

        # Send the message to the WebSocket
        await self.send(text_data=json.dumps({
            'message': message
        }))

    async def save_message(self, message):
        from .models import Message
        user1_id, user2_id = sorted(self.room_name.split('_'))
        sender = self.scope['user']
        receiver_id = user2_id if str(sender.id) == user1_id else user1_id
        receiver = await sync_to_async(User.objects.get)(id=receiver_id)

        await sync_to_async(Message.objects.create)(
            sender=sender,
            receiver=receiver,
            content=message
        )