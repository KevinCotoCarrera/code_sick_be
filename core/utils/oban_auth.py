"""
Authentication utilities for Oban worker endpoints.
"""
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.response import Response
from rest_framework.renderers import JSONRenderer
from rest_framework import status
from django.conf import settings
import os


class ObanTokenAuthentication(BaseAuthentication):
    """
    Custom authentication for Oban workers.
    Checks X-Oban-Token header against OBAN_API_TOKEN environment variable.
    """
    
    def authenticate(self, request):
        """
        Authenticate Oban worker requests by validating the token.
        
        Returns:
            tuple: (None, None) if authenticated
            
        Raises:
            AuthenticationFailed: If token is missing or invalid
        """
        token = request.headers.get('X-Oban-Token')
        expected_token = os.getenv('OBAN_API_TOKEN')
        
        if not expected_token:
            raise AuthenticationFailed('OBAN_API_TOKEN not configured on server')
        
        if not token:
            raise AuthenticationFailed('X-Oban-Token header is required')
        
        if token != expected_token:
            raise AuthenticationFailed('Invalid Oban token')
        
        # Return None for user since Oban workers don't have user context
        return (None, None)


def oban_auth_check(request):
    """
    Utility to check Oban token and allowed origin for API requests.
    Returns None if authorized, otherwise a Response object with error.
    
    This matches the pattern used in feedback.py for consistency.
    
    Args:
        request: Django request object
        
    Returns:
        None if authorized, Response object with error if not authorized
    """
    token = request.headers.get("X-Oban-Token")
    origin = request.headers.get("Origin") or request.headers.get("Referer")
    allowed_origin = getattr(settings, "OBAN_ALLOWED_ORIGIN", None)
    
    if not token or token != getattr(settings, "OBAN_API_TOKEN", None):
        response = Response(
            {"detail": "Unauthorized - Invalid token"}, 
            status=status.HTTP_401_UNAUTHORIZED
        )
        response.accepted_renderer = JSONRenderer()
        response.accepted_media_type = "application/json"
        response.renderer_context = {}
        return response
    
    if origin and origin != allowed_origin:
        response = Response(
            {"detail": "Unauthorized - Invalid origin"}, 
            status=status.HTTP_401_UNAUTHORIZED
        )
        response.accepted_renderer = JSONRenderer()
        response.accepted_media_type = "application/json"
        response.renderer_context = {}
        return response
    
    return None

