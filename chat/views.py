from django.shortcuts import render, get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from users.models import CustomUser
from django.contrib.auth import get_user_model
User = get_user_model()
@login_required
def search_user(request):
    if request.method == 'POST':
        unique_id = request.POST.get('unique_id')
        user = get_object_or_404(User, unique_id=unique_id)
        return render(request, 'chat/chat.html', {'receiver': user})
    return render(request, 'chat/search.html')
from django.shortcuts import render

def chat_room(request, room_name):
    return render(request, 'chat/chat.html', {
        'room_name': room_name
    })
@login_required
def chat_with_user(request, user_id):
    receiver = get_object_or_404(CustomUser, id=user_id)
    room_name = '_'.join(sorted([str(request.user.id), str(receiver.id)]))
    return render(request, 'chat/chat.html', {
        'room_name': room_name,
        'receiver': receiver
    })