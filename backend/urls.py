# backend/urls.py
from django.contrib import admin
from django.urls import path, include
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions

# Import the new IndexView
from core.views import IndexView

schema_view = get_schema_view(
   openapi.Info(
      title="PR System API",
      default_version='v1',
      description="API documentation for PR System",
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # Add this new line for the root URL
    path('', IndexView.as_view(), name='index'),
    
    # Your existing URL patterns
    path('admin/', admin.site.urls),
    path('v1/', include('core.urls')),
    # API Documentation
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
