import os
from django.db import models
from django.conf import settings
from django.utils import timezone
from django.contrib.auth import get_user_model

User = get_user_model()


def upload_to_message(instance, filename):
    """
    Store user uploads under /media/messages/<sender_id>/<filename>
    """
    return f"messages/{instance.sender.id}/{filename}"


class Message(models.Model):
    MESSAGE_TYPES = (
        ('text', 'Text'),
        ('audio', 'Audio'),
        ('file', 'File'),
    )

    sender = models.ForeignKey(User, related_name='sent_messages', on_delete=models.CASCADE)
    receiver = models.ForeignKey(User, related_name='received_messages', on_delete=models.CASCADE)
    message_type = models.CharField(max_length=10, choices=MESSAGE_TYPES)
    timestamp = models.DateTimeField(default=timezone.now)
    content_text = models.TextField(blank=True, null=True)
    content_file = models.FileField(upload_to=upload_to_message, blank=True, null=True)
    content_url = models.URLField(blank=True, null=True)

    def save(self, *args, **kwargs):
        """
        Automatically populate content_url when a file is uploaded.
        """
        super().save(*args, **kwargs)
        if self.content_file and not self.content_url:
            self.content_url = f"{settings.MEDIA_URL}{self.content_file.name}"
            # Save the URL
            super().save(update_fields=["content_url"])

    def __str__(self):
        return f"{self.sender} -> {self.receiver} [{self.message_type}] @ {self.timestamp}"
