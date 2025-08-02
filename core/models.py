from django.contrib.auth import get_user_model
from django.db import models
from django.utils.timezone import now
from uuid import uuid4

CustomUser = get_user_model()

class SenderModel(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="sender_profile")

    def __str__(self):
        return self.user.get_username()
    
class ReceiverModel(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="receiver_profile")

    def __str__(self):
        return self.user.get_username()

class ChatModel(models.Model):
    sender = models.ForeignKey(SenderModel, on_delete=models.CASCADE)
    receiver = models.ForeignKey(ReceiverModel, on_delete=models.CASCADE)
    text = models.TextField()
    log = models.DateTimeField(default=now)

    def __str__(self):
        return f'{self.sender.user.get_username()} chats {self.receiver.user.get_username()}'
    
class ChatKeyModel(models.Model):
    key = models.UUIDField(default=uuid4)
    usernames = models.JSONField(default=list)

    def __str__(self):
        return ', '.join(self.usernames)
    
    @classmethod
    def get_by_usernames(cls, usernames):
        usernames.sort()
        return cls.objects.filter(usernames=usernames).first()
