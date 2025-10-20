from rest_framework.views import APIView
from django.core.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
import os
from users.models import User
from chat.models import Message
from chat.serializers import MessageSerializer
from chat.utils import validate_file_extension_and_size, ALLOWED_AUDIO_EXTENSIONS, ALLOWED_DOC_EXTENSIONS, ALLOWED_IMAGE_EXTENSIONS


class SendMessageAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        data = request.data.copy()
        receiver = get_object_or_404(User, pk=data.get('receiver'))
        content_text = data.get('content_text')
        file_obj = request.FILES.get('content_file')

        if not content_text and not file_obj:
            return Response({'detail': 'Either content_text or content_file is required.'},
                            status=status.HTTP_400_BAD_REQUEST)

        message_type = 'text'

        if file_obj:
            try:
                validate_file_extension_and_size(file_obj)
            except ValidationError as e:
                return Response({'detail': str(e)}, status=status.HTTP_400_BAD_REQUEST)

            ext = os.path.splitext(file_obj.name.lower())[1]

            if ext in ALLOWED_AUDIO_EXTENSIONS:
                message_type = 'audio'
            elif ext in ALLOWED_IMAGE_EXTENSIONS or ext in ALLOWED_DOC_EXTENSIONS:
                message_type = 'file'

        msg = Message.objects.create(
            sender=user,
            receiver=receiver,
            message_type=message_type,
            content_text=content_text if content_text else '',
            content_file=file_obj if file_obj else None
        )

        # Set content_url after saving if file present
        if file_obj:
            msg.content_url = request.build_absolute_uri(msg.content_file.url)
            msg.save(update_fields=["content_url"])

        return Response(MessageSerializer(msg, context={'request': request}).data,
                        status=status.HTTP_201_CREATED)
