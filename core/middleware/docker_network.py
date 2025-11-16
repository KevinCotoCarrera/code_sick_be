class DockerNetworkMiddleware:
    """
    Middleware to handle Docker internal network requests.
    Sets the X-Forwarded-Proto header to 'https' for requests coming from Docker internal networks
    to prevent SSL redirects for internal services like Oban.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # For Docker internal requests (172.x.x.x), fake the HTTPS header
        # This prevents SECURE_SSL_REDIRECT from redirecting internal requests
        if request.META.get('REMOTE_ADDR', '').startswith('172.'):
            request.META['HTTP_X_FORWARDED_PROTO'] = 'https'
        return self.get_response(request)