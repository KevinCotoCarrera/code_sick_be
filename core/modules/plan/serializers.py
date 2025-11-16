from rest_framework import serializers
from core.models.plan import Plan, UserPlan, PlanFeature


class PlanFeatureSerializer(serializers.ModelSerializer):
    """Serializer for PlanFeature"""
    class Meta:
        model = PlanFeature
        fields = ['id', 'name', 'description', 'display_order']


class PlanSerializer(serializers.ModelSerializer):
    """Serializer for Plan details"""
    features = PlanFeatureSerializer(many=True, read_only=True)
    
    class Meta:
        model = Plan
        fields = [
            'id',
            'name',
            'description',
            'tagline',
            'price',
            'price_currency',
            'is_active',
            'features',
        ]


class UserPlanSerializer(serializers.ModelSerializer):
    """Serializer for UserPlan with plan details"""
    plan_details = PlanSerializer(source='plan', read_only=True)
    username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = UserPlan
        fields = [
            'id',
            'user',
            'username',
            'plan',
            'plan_details',
            'activated_at',
        ]
        read_only_fields = ['id', 'user', 'activated_at']


class PlanUpgradeSerializer(serializers.Serializer):
    """Serializer for plan upgrade request"""
    plan_id = serializers.IntegerField()
    
    # Placeholder for payment processor integration
    payment_method = serializers.CharField(required=False, allow_blank=True)
    payment_token = serializers.CharField(required=False, allow_blank=True)
    
    def validate_plan_id(self, value):
        """Ensure the plan exists and is active"""
        try:
            plan = Plan.objects.get(id=value, is_active=True)
            return value
        except Plan.DoesNotExist:
            raise serializers.ValidationError("Invalid or inactive plan")
