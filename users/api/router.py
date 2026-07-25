from django.urls import path
from .views import RegisterView
from rest_framework_simplejwt.views import (
TokenRefreshView
)
from users.api.views import LoginView

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', LoginView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

