from django.urls import path
from users.services.signup.views import SignupView
from users.services.login.views import LoginView

urlpatterns = [
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
]
