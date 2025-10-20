from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from users.models import User
from users.serializers import UserSerializer


class LoginView(APIView):
    """
    User login endpoint
    """
    permission_classes = [AllowAny]

    def post(self, request):
        # User can login with username OR email
        username_or_email = request.data.get('username') or request.data.get('email')
        password = request.data.get('password')

        if not username_or_email or not password:
            return Response({'detail': 'Username/email and password required.'},
                            status=status.HTTP_400_BAD_REQUEST)

        # Try authenticate using username
        user = authenticate(request, username=username_or_email, password=password)

        # If not found, try authenticate using email
        if not user:
            try:
                user_obj = User.objects.get(email=username_or_email)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                user = None

        if not user:
            return Response({'detail': 'Invalid credentials.'}, status=status.HTTP_401_UNAUTHORIZED)

        # Generate JWT tokens
        refresh = RefreshToken.for_user(user)
        access_token = str(refresh.access_token)

        # Include user info in response
        user_data = UserSerializer(user).data

        return Response({
            'user': user_data,
            'access': access_token,
            'refresh': str(refresh),
        }, status=status.HTTP_200_OK)
