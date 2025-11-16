from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from core.models import Account
from core.modules.account.serializers import AccountSerializer, AccountUpdateSerializer
import logging

logger = logging.getLogger(__name__)


class AccountViewSet(viewsets.ViewSet):
    """
    ViewSet for user account settings.
    
    Endpoints:
    - GET /account/me/ - Get current user's account settings
    - PATCH /account/me/ - Update account settings (language preference)
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def me(self, request):
        """
        Get or update current user's account settings.
        
        GET /account/me/
        PATCH /account/me/
        
        Update body:
        {
            "language_preference": "th"
        }
        """
        try:
            account = Account.objects.get(user=request.user)
        except Account.DoesNotExist:
            # Create account if it doesn't exist
            account = Account.objects.create(user=request.user)
        
        if request.method == 'GET':
            serializer = AccountSerializer(account)
            return Response(serializer.data)
        
        elif request.method in ['PUT', 'PATCH']:
            serializer = AccountUpdateSerializer(account, data=request.data, partial=True)
            
            try:
                serializer.is_valid(raise_exception=True)
                serializer.save()
                logger.info(f"Account settings updated for user {request.user.username}")
                
                # Return full account data
                response_serializer = AccountSerializer(account)
                return Response(response_serializer.data)
            except Exception as e:
                logger.error(f"Error updating account settings: {str(e)}")
                return Response(
                    {"error": str(e)},
                    status=status.HTTP_400_BAD_REQUEST
                )
