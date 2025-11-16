from django.urls import path
from core.modules.profile.views import ProfileViewSet

urlpatterns = [
    # Profile settings
    path('me/', ProfileViewSet.as_view({'get': 'me'}), name='profile-me'),
    
    # User profile
    path('user/', ProfileViewSet.as_view({'get': 'user', 'put': 'user', 'patch': 'user'}), name='profile-user'),
    
]
