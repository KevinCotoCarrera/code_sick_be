from django.db import models
from django.contrib.auth.models import User


class PlanFeature(models.Model):
    """
    Individual features that can be assigned to plans.
    Examples: "Up to 500 reviews/month", "Advanced AI categorization", etc.
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, help_text="Detailed description of the feature")
    display_order = models.IntegerField(default=0, help_text="Order in which to display features")
    
    class Meta:
        ordering = ['display_order', 'name']
    
    def __str__(self):
        return self.name


class Plan(models.Model):
    """
    Subscription plans with different feature sets.
    
    Available Plans:
    - Starter: Free plan with basic features
    - Growth: ฿2,500/month - Perfect for established restaurants
    - Enterprise: Custom pricing for large operations
    """
    
    PLAN_TIERS = [
        ('Starter', 'Starter Plan'),
        ('Growth', 'Growth Plan'),
        ('Enterprise', 'Enterprise Plan'),
    ]
    
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    price_currency = models.CharField(max_length=3, default='THB', help_text="Currency code (THB, USD, etc.)")
    tagline = models.CharField(max_length=255, blank=True, help_text="Short marketing tagline")
    is_active = models.BooleanField(default=True)
    
    # Limits
    
    # Features (many-to-many relationship)
    features = models.ManyToManyField(PlanFeature, related_name='plans', blank=True)
    


class UserPlan(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    plan = models.ForeignKey(Plan, on_delete=models.SET_NULL, null=True)
    activated_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    # Add fields like payment_ref, source, etc.

    def __str__(self):
        return f"{self.user.username}: {self.plan.name if self.plan else 'No Plan'}"
