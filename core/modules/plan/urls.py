from django.urls import path
from core.modules.plan.views import PlanViewSet

urlpatterns = [
    path('available/', PlanViewSet.as_view({'get': 'available'}), name='plan-available'),
    path('current/', PlanViewSet.as_view({'get': 'current'}), name='plan-current'),
    path('upgrade/', PlanViewSet.as_view({'post': 'upgrade'}), name='plan-upgrade'),
]
