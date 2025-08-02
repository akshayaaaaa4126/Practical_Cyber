from django.shortcuts import render
from users.models import CustomUser
from django.conf import settings
from django.contrib.auth import get_user_model
User = get_user_model()
def leaderboard(request):
    users = CustomUser.objects.order_by('-score')[:10]  # Top 10 users
    return render(request, 'leaderboard/leaderboard.html', {'users': users})