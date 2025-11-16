# Business logic for authentication, registration, and email verification can go here.
# from core.utils import assign_default_plan_to_user, send_verification_email
import requests
from django.conf import settings
from core.models import Plan, UserPlan

# You can add more auth-related business logic here as needed.
def send_verification_email(user):
    profile = user.profile
    token = profile.email_verification_token
    verify_url = f"{settings.SITE_URL}/verify-email/?token={token}"

    response = requests.post(
        f"https://api.mailgun.net/v3/{settings.MAILGUN_DOMAIN}/messages",
        auth=("api", settings.MAILGUN_API_KEY),
        data={
            "from": f"Your App <noreply@{settings.MAILGUN_DOMAIN}>",
            "to": [user.email],
            "subject": "Verify your email address",
            "text": f"Hi {user.username},\n\nClick the link to verify your email: {verify_url}\n\nThanks!"
        }
    )
    import logging
    logger = logging.getLogger(__name__)
    logger.info("Mailgun status code: %s", response.status_code)
    logger.debug("Mailgun response: %s", response.text)
    return response

def assign_default_plan_to_user(user):
    if not hasattr(user, 'userplan'):
        try:
            default_plan = Plan.objects.get(name="Starter")
        except Plan.DoesNotExist:
            raise ValueError("Starter plan not found. Please run migrations first.")
        
        UserPlan.objects.create(user=user, plan=default_plan)
