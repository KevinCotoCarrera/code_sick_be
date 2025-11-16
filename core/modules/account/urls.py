from django.urls import path
from core.modules.account.views import AccountViewSet

urlpatterns = [
    path('me/', AccountViewSet.as_view({'get': 'me', 'put': 'me', 'patch': 'me'}), name='account-me'),
]
