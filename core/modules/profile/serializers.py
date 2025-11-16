from rest_framework import serializers
from django.contrib.auth.models import User
from core.models.business import Business, BusinessCategory


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer for User profile information"""
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'date_joined',
        ]
        read_only_fields = ['id', 'username', 'date_joined']



class ProfileSettingsSerializer(serializers.Serializer):
    """Combined serializer for profile settings page"""
    user = UserProfileSerializer(read_only=True)
