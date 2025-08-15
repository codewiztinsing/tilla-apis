from rest_framework import generics
from accounts.models import User
from rest_framework.serializers import ModelSerializer
from rest_framework.permissions import AllowAny
from accounts.serialzers import RegisterSerializer
from accounts.tasks import send_welcome_email

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer


    def perform_create(self, serializer):
        print("serializer.validated_data ",serializer.validated_data)
        user = serializer.save(is_active=False)
        send_welcome_email.delay(user.id, user.email, user.username)
        return user
