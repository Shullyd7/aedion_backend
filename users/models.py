from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    # use username field from AbstractUser but we'll require email unique
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=255)


    ROLE_CHOICES = (
    ('user', 'User'),
    ('admin', 'Admin'),
    ('dermatologist', 'Dermatologist'),
    )
    role = models.CharField(max_length=32, choices=ROLE_CHOICES, default='user')


    REQUIRED_FIELDS = ['email']


    def __str__(self):
        return f"{self.email} ({self.role})"