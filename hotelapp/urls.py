from django.urls import path
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

from . import views

urlpatterns = [
    path('accounts/login/', lambda request: redirect('login')),
    
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', lambda request: redirect('login'), name='home'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('rooms/', views.room_list, name='room_list'),
    path('book/<int:room_id>/', views.book_room, name='book_room'),
    path('history/', views.booking_history, name='booking_history'),
    path('staff-dashboard/', views.staff_dashboard, name='staff_dashboard'),
]

