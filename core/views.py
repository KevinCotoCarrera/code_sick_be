from django.shortcuts import redirect
from django.views.generic import RedirectView

class IndexView(RedirectView):
    """
    Redirect root URL to Swagger documentation
    """
    def get_redirect_url(self, *args, **kwargs):
        return '/swagger/'