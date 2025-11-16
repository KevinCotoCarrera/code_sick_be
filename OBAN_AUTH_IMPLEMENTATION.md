# Oban Authentication Implementation

## Overview

Centralized authentication helper for Oban worker endpoints to ensure secure communication between the Elixir/Oban backend and Django API.

## Implementation

### Centralized Helper: `core/utils/oban_auth.py`

The `oban_auth_check()` function provides:

1. **Token Validation**: Checks `X-Oban-Token` header against `OBAN_API_TOKEN` environment variable
2. **Origin Validation**: Checks request origin against `OBAN_ALLOWED_ORIGIN` setting
3. **Consistent Error Responses**: Returns properly formatted JSON error responses

### Usage Pattern

```python
from core.utils.oban_auth import oban_auth_check

@api_view(['POST'])
def my_oban_endpoint(request):
    # Check Oban authentication
    auth_response = oban_auth_check(request)
    if auth_response:
        return auth_response

    # Continue with endpoint logic
    ...
```

## Updated Endpoints

All Oban-accessible endpoints now use the centralized `oban_auth_check()`:

1. **`/v1/feedback/enrich-feedback/`** - Add AI labels to feedback
2. **`/v1/feedback/feedbacks-with-labels/`** - Fetch labeled feedbacks
3. **`/v1/feedback/summary/`** - Create feedback summary
4. **`/v1/feedback/summary/{id}/`** - Get summary by ID
5. **`/v1/feedback/send-email/`** - Send summary email

## Configuration

### Required Environment Variables

```bash
# .env.development or .env.production
OBAN_API_TOKEN=your-secure-token-here
OBAN_ALLOWED_ORIGIN=pr_oban  # or your Elixir service identifier
```

### settings.py

```python
OBAN_API_TOKEN = os.getenv('OBAN_API_TOKEN')
OBAN_ALLOWED_ORIGIN = os.getenv('OBAN_ALLOWED_ORIGIN')
```

## Security Features

1. **Token Authentication**: Prevents unauthorized access to internal APIs
2. **Origin Validation**: Ensures requests come from authorized Oban service
3. **Consistent Error Handling**: Returns 401 Unauthorized for failed authentication
4. **No User Context Required**: Works without Django user authentication

## Error Responses

### Invalid Token

```json
{
  "detail": "Unauthorized - Invalid token"
}
```

Status: `401 Unauthorized`

### Invalid Origin

```json
{
  "detail": "Unauthorized - Invalid origin"
}
```

Status: `401 Unauthorized`

## Testing

### Test Authentication

```bash
# Without token (should fail)
curl -X POST http://localhost:8000/v1/feedback/summary/ \
  -H "Content-Type: application/json" \
  -d '{...}'

# With valid token (should succeed)
curl -X POST http://localhost:8000/v1/feedback/summary/ \
  -H "Content-Type: application/json" \
  -H "X-Oban-Token: your-token-here" \
  -d '{...}'
```

## Alternative: Class-Based Authentication

For class-based views, use `ObanTokenAuthentication`:

```python
from rest_framework.views import APIView
from core.utils.oban_auth import ObanTokenAuthentication

class MyObanView(APIView):
    authentication_classes = [ObanTokenAuthentication]
    permission_classes = []

    def post(self, request):
        # Authentication handled automatically
        ...
```

## Migration Notes

- **Before**: Each view had its own `oban_auth_check()` implementation
- **After**: All views import from `core.utils.oban_auth`
- **Benefit**: Single source of truth, easier to update security logic

## Future Enhancements

1. **Rate Limiting**: Add per-token rate limiting
2. **Token Rotation**: Support multiple valid tokens for rolling updates
3. **Audit Logging**: Log all authentication attempts
4. **IP Whitelisting**: Additional layer of security by IP address
