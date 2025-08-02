from django.urls import path
from . import views

urlpatterns = [
    path('search/', views.search_user, name='search_user'),
    path('<int:user_id>/', views.chat_with_user, name='chat_with_user'),
]