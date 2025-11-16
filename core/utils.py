import requests
from django.conf import settings
from pathlib import Path
import environ
import os
import base64
import hmac
import hashlib
# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

env = environ.Env()

environ.Env.read_env(os.path.join(BASE_DIR, '.env')) 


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
    print("Mailgun status code:", response.status_code)
    print("Mailgun response:", response.text)
    return response

def assign_default_plan_to_user(user):
    from .models import Plan, UserPlan
    if not hasattr(user, 'userplan'):
        # Get the existing Starter plan from database (created by migration)
        try:
            default_plan = Plan.objects.get(name="Starter")
        except Plan.DoesNotExist:
            raise ValueError("Starter plan not found. Please run migrations first.")
        
        UserPlan.objects.create(user=user, plan=default_plan)

from core.modules.qr.services import generate_qr_token

# we would only know the token and we need to find what business belongs to this token

from core.modules.qr.services import find_business_by_qr_token
