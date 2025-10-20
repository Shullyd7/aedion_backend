from rest_framework import serializers
from users.models import User
from chat.models import Message
from users.serializers import UserSerializer


class MessageSerializer(serializers.ModelSerializer):
    sender = UserSerializer(read_only=True)
    receiver = UserSerializer(read_only=True)

    class Meta:
        model = Message
        fields = [
            'id', 'sender', 'receiver', 'message_type',
            'timestamp', 'content_text', 'content_url'
        ]
