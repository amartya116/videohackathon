from django.urls import path
from . import views

app_name = 'videohackathonapp'
urlpatterns = [
    path('chat/', views.chatbot, name='chatbot'),
]