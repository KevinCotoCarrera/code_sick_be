

from django.db import models
from django.contrib.auth.models import User


class Account(models.Model):
    """
    User account settings including email verification and language preference.
    Renamed from Profile to better reflect its purpose.
    """
    LANGUAGE_CHOICES = [
        ('en', 'English'),
        ('th', 'Thai'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='account')
    is_email_verified = models.BooleanField(default=False)
    email_verification_token = models.CharField(max_length=128, blank=True, null=True)
    language_preference = models.CharField(
        max_length=2,
        choices=LANGUAGE_CHOICES,
        default='en',
        help_text="Preferred language for the user interface"
    )
    
    def __str__(self):
        return f"{self.user.username}'s account"
    
    class Meta:
        db_table = 'core_account'  # Use the correct table name