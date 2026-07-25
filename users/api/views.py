from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

from users.api.serializers import UserReadSerializer, UserWriteSerializer, CustomerTokenObtainPairSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class = UserWriteSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            UserReadSerializer(user).data,
            status=status.HTTP_201_CREATED
        )

class LoginView(TokenObtainPairView):
    serializer_class = CustomerTokenObtainPairSerializer



