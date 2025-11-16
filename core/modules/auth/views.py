from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from core.modules.auth.serializers import RegisterSerializer, UserSerializer
from core.modules.auth.services import assign_default_plan_to_user, send_verification_email
from core.models import Account  # Renamed from Profile
from rest_framework.views import APIView
from django.contrib.auth.models import User

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        send_verification_email(user)
        return Response({
            "message": "Registration successful. Please check your email to verify your account."
        }, status=status.HTTP_201_CREATED)

class UserDetailView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [AllowAny]
    queryset = User.objects.all()

class VerifyEmailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        token = request.query_params.get("token")
        if not token:
            return Response({"error": "Token is required."}, status=status.HTTP_400_BAD_REQUEST)
        try:
            account = Account.objects.get(email_verification_token=token)
            account.is_email_verified = True
            account.email_verification_token = None
            account.save()
            user = account.user
            assign_default_plan_to_user(user)
            refresh = RefreshToken.for_user(user)
            return Response({
                "message": "Email verified successfully.",
                "refresh": str(refresh),
                "access": str(refresh.access_token),
            })
        except Account.DoesNotExist:
            return Response({"error": "Invalid or expired token."}, status=status.HTTP_400_BAD_REQUEST)
