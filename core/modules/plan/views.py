from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from core.models.plan import Plan, UserPlan
from core.modules.plan.serializers import (
    PlanSerializer,
    UserPlanSerializer,
    PlanUpgradeSerializer
)
import logging

logger = logging.getLogger(__name__)


class PlanViewSet(viewsets.ViewSet):
    """
    ViewSet for plan management.
    
    Endpoints:
    - GET /plan/available/ - List all available plans (public)
    - GET /plan/current/ - Get current user's plan
    - POST /plan/upgrade/ - Upgrade to a new plan
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def get_permissions(self):
        """
        Allow unauthenticated access to available plans.
        """
        if self.action == 'available':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]
    
    def available(self, request):
        """
        Get all available plans.
        
        GET /plan/available/
        Public endpoint - no authentication required.
        """
        plans = Plan.objects.filter(is_active=True).order_by('price')
        serializer = PlanSerializer(plans, many=True)
        return Response(serializer.data)
    
    def current(self, request):
        """
        Get current user's plan.
        
        GET /plan/current/
        """
        try:
            user_plan = UserPlan.objects.get(user=request.user)
            serializer = UserPlanSerializer(user_plan)
            return Response(serializer.data)
        except UserPlan.DoesNotExist:
            return Response(
                {"error": "No plan assigned to user"},
                status=status.HTTP_404_NOT_FOUND
            )
    
    def upgrade(self, request):
        """
        Upgrade user's plan.
        
        POST /plan/upgrade/
        
        Request body:
        {
            "plan_id": 2,
            "payment_method": "credit_card",  // Optional - for future payment integration
            "payment_token": "tok_xxx"  // Optional - for future payment integration
        }
        
        Note: Payment processing is not implemented yet.
        This endpoint currently just updates the plan without charging.
        """
        serializer = PlanUpgradeSerializer(data=request.data)
        
        try:
            serializer.is_valid(raise_exception=True)
            plan_id = serializer.validated_data['plan_id']
            new_plan = Plan.objects.get(id=plan_id)
            
            # Get or create user plan
            user_plan, created = UserPlan.objects.get_or_create(
                user=request.user,
                defaults={'plan': new_plan}
            )
            
            if not created:
                # Update existing plan
                old_plan = user_plan.plan
                user_plan.plan = new_plan
                user_plan.activated_at = timezone.now()
                user_plan.save()
                
                logger.info(f"User {request.user.username} upgraded from {old_plan.name} to {new_plan.name}")
                message = f"Successfully upgraded from {old_plan.name} to {new_plan.name}"
            else:
                logger.info(f"User {request.user.username} assigned to {new_plan.name}")
                message = f"Successfully assigned to {new_plan.name}"
            
            # TODO: Integrate payment processor here
            # payment_result = process_payment(
            #     user=request.user,
            #     plan=new_plan,
            #     payment_method=serializer.validated_data.get('payment_method'),
            #     payment_token=serializer.validated_data.get('payment_token')
            # )
            
            response_serializer = UserPlanSerializer(user_plan)
            return Response({
                "message": message,
                "plan": response_serializer.data,
                "payment_status": "pending_implementation"  # Placeholder
            }, status=status.HTTP_200_OK)
            
        except Plan.DoesNotExist:
            return Response(
                {"error": "Plan not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            logger.error(f"Error upgrading plan: {str(e)}")
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
