from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator
import os
from users.models import User
from chat.models import Message
from chat.serializers import MessageSerializer


class ChatHistoryAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, user_id):
        user = request.user
        other_user = get_object_or_404(User, pk=user_id)

        messages = Message.objects.filter(
            sender__in=[user, other_user],
            receiver__in=[user, other_user]
        ).order_by('timestamp')

        # Pagination
        limit = int(request.GET.get('limit', 20))
        offset = int(request.GET.get('offset', 0))

        paginator = Paginator(messages, limit)
        page_number = (offset // limit) + 1
        page_obj = paginator.get_page(page_number)

        serializer = MessageSerializer(page_obj.object_list, many=True, context={'request': request})
        return Response({
            'count': paginator.count,
            'next_offset': offset + limit if page_obj.has_next() else None,
            'results': serializer.data
        })