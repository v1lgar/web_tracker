from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.habit_list, name='habit-list'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='habits/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('habit/new/', views.habit_create, name='habit-create'),
    path('habit/<int:habit_id>/', views.habit_detail, name='habit-detail'),
    path('habit/<int:habit_id>/edit/', views.habit_update, name='habit-edit'),
    path('habit/<int:habit_id>/delete/', views.habit_delete, name='habit-delete'),
    path('habit/<int:habit_id>/toggle/<str:status>/', views.toggle_completion, name='toggle-completion'),
    path('statistics/', views.statistics, name='statistics'),
]
