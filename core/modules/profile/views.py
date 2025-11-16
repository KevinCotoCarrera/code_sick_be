from rest_framework import viewsets, status, permissions
from rest_framework.response import Response
from core.modules.profile.serializers import (
    UserProfileSerializer,

)
import logging

logger = logging.getLogger(__name__)


class ProfileViewSet(viewsets.ViewSet):
    """
    ViewSet for user profile and business settings.
    
    Endpoints:
    - GET /profile/me/ - Get user profile
    - PUT /profile/user/ - Update user profile information
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def me(self, request):
        """
        Get complete profile settings including user info and all businesses.
        
        GET /profile/me/
        
        Returns:
        {
            "user": {...},
            "businesses": [...]
        }
        """
        user = request.user
        
        data = {
            'user': UserProfileSerializer(user).data,
        }
        
        return Response(data)
    
    def user(self, request):
        """
        Get or update user profile information.
        
        GET /profile/user/
        PUT/PATCH /profile/user/
        
        Update body:
        {
            "email": "user@example.com",
            "first_name": "John",
            "last_name": "Doe"
        }
        """
        user = request.user
        
        if request.method == 'GET':
            serializer = UserProfileSerializer(user)
            return Response(serializer.data)
        
        elif request.method in ['PUT', 'PATCH']:
            partial = request.method == 'PATCH'
            serializer = UserProfileSerializer(user, data=request.data, partial=partial)
            
            try:
                serializer.is_valid(raise_exception=True)
                serializer.save()
                logger.info(f"User profile updated for {user.username}")
                return Response(serializer.data)
            except Exception as e:
                logger.error(f"Error updating user profile: {str(e)}")
                return Response(
                    {"error": str(e)},
                    status=status.HTTP_400_BAD_REQUEST
                )
    
