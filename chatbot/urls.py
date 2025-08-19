from django.urls import path
from .views import ChatBotView

urlpatterns = [
    path('chatbot/', ChatBotView.as_view(), name='chatbot-endpoint'),     # avec slash
    path('chatbot', ChatBotView.as_view()),                               # sans slash
]
