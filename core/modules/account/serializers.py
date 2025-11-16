from rest_framework import serializers
from core.models import Account
from core.models.plan import Plan


class AccountSerializer(serializers.ModelSerializer):
    """Serializer for Account settings"""
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)
    current_plan = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = Account
        fields = [
            'id',
            'username',
            'email',
            'language_preference',
            'is_email_verified',
            'current_plan',
        ]
        read_only_fields = ['id', 'is_email_verified']
    
    def get_current_plan(self, obj):
        """Get the user's current plan information"""
        try:
            user_plan = obj.user.userplan
            if user_plan and user_plan.plan:
                return {
                    'id': user_plan.plan.id,
                    'name': user_plan.plan.name,
                    'price': str(user_plan.plan.price),
                    'description': user_plan.plan.description,
                }
            return None
        except:
            return None


class AccountUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating Account settings"""
    class Meta:
        model = Account
        fields = ['language_preference']
    
    def validate_language_preference(self, value):
        """Ensure language is one of the allowed choices"""
        if value not in ['en', 'th']:
            raise serializers.ValidationError("Language must be 'en' or 'th'")
        return value
