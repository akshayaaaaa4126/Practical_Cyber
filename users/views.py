from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')
# users/views.py
from django.shortcuts import render, redirect

from django.contrib.auth import login
from .forms import CustomUserCreationForm  # Import the custom form

def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Log the user in after signup
            return redirect('home')  # Redirect to the home page after signup
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})
from django.shortcuts import render
from django.contrib.auth import get_user_model
from .forms import UserSearchForm

User = get_user_model()

def search_user(request):
    form = UserSearchForm(request.GET or None)
    users = []

    if form.is_valid():
        query = form.cleaned_data['query']
        # Search for users by username or unique_id
        users = User.objects.filter(
            username__icontains=query
        ) | User.objects.filter(
            unique_id__icontains=query
        )

    return render(request, 'search.html', {
        'form': form,
        'users': users
    })
from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)  # Log out the user
    return redirect('login')  # Redirect to the login page
# users/views.py
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import CustomUser

@login_required
def profile(request):
    user = get_object_or_404(CustomUser, id=request.user.id)
    return render(request, 'profile.html', {'user': user})
# users/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm
from .models import CustomUser

@login_required
def edit_profile(request):
    user = request.user
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=user)
    return render(request, 'edit_profile.html', {'form': form})
