from django.urls import path
from . import views


urlpatterns = [
    path('', views.entry_list, name='entry_list'),
    path('saved/', views.saved_entries, name='saved_entries'),
    path('emotions/create/', views.emotion_create, name='emotion_create'),
    path('emotions/<int:pk>/edit/', views.emotion_edit, name='emotion_edit'),
    path('emotions/<int:pk>/delete/', views.emotion_delete, name='emotion_delete'),
    path('emotions/<int:pk>/', views.emotion_detail, name='emotion_detail'),
    path('thoughts/create/', views.thought_create, name='thought_create'),
    path('thoughts/<int:pk>/edit/', views.thought_edit, name='thought_edit'),
    path('thoughts/<int:pk>/delete/', views.thought_delete, name='thought_delete'),
    path('thoughts/<int:pk>/', views.thought_detail, name='thought_detail'),
    path('plans/create/', views.plan_create, name='plan_create'),
    path('plans/<int:pk>/edit/', views.plan_edit, name='plan_edit'),
    path('plans/<int:pk>/delete/', views.plan_delete, name='plan_delete'),
    path('plans/<int:pk>/', views.plan_detail, name='plan_detail'),
]