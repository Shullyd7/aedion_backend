from django.urls import path
from chat.services.sendmessage.views import SendMessageAPIView
from chat.services.chathistory.views import ChatHistoryAPIView

urlpatterns = [
    path('send/', SendMessageAPIView.as_view(), name='send-message'),
    path('history/<int:user_id>/', ChatHistoryAPIView.as_view(), name='chat-history')
]
