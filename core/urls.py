# core/urls.py
from django.urls import include, path

urlpatterns = [
    path('profile/', include('core.modules.profile.urls')),  # Add profile URLs
    path('account/', include('core.modules.account.urls')),  # Add account URLs
    path('plan/', include('core.modules.plan.urls')),  # Add plan URLs
    path('', include('core.modules.auth.urls')),
]


