from django.views.generic import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.contrib.auth import get_user_model
from .models import SenderModel, ReceiverModel, ChatModel
from django.http import HttpResponse

# Get the custom User model
User = get_user_model()

class HomeView(LoginRequiredMixin, View):
    http_method_names = ['get']

    def get(self, request, *args, **kwargs):
        # Add all users to the context, including the current authenticated user
        context = {
            'users': User.objects.all()
        }
        return render(request, 'core/home.html', context)

class ChatView(LoginRequiredMixin, View):
    http_method_names = ['get']

    def get(self, request, user2_pk, *args, **kwargs):
        user1 = User.objects.get(pk=request.user.pk)
        user2 = User.objects.get(pk=user2_pk)

    # Ensure sender profiles exist
        if not hasattr(user1, 'sender_profile') or not hasattr(user2, 'sender_profile'):
            return HttpResponse("Error: One or both users are missing sender profiles.", status=400)

        user1_sender = user1.sender_profile
        user2_sender = user2.sender_profile

        user1_receiver = user1.receiver_profile
        user2_receiver = user2.receiver_profile

        user1_chats = ChatModel.objects.filter(sender=user1_sender, receiver=user2_receiver)
        user2_chats = ChatModel.objects.filter(sender=user2_sender, receiver=user1_receiver)

        chats = list(user1_chats) + list(user2_chats)
        chats.sort(key=lambda chat: chat.pk)

        context = {
            'chats': chats,
            'user2': user2
        }
        return render(request, 'core/chat.html', context)
    
    def sort_pk(self, model):
        '''Returns `model.pk` for sorting a queryset of Django models.'''
        return model.pk