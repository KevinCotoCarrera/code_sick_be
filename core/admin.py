from django.contrib import admin
from core.models.plan import Plan, UserPlan, PlanFeature
from core.models import Business, BusinessCategory, Feedback, FeedbackLabel, FeedbackSummary, SocialLink, BusinessSocialLink, NotificationPreference






@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "price_currency", "is_active")
    search_fields = ("name", "description")
    list_filter = ("is_active", "price_currency")
    filter_horizontal = ("features",)
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'tagline', 'is_active')
        }),
        ('Pricing & Limits', {
            'fields': ('price', 'price_currency')
        }),
        ('Features', {
            'fields': ('features',)
        }),
     
    )


@admin.register(PlanFeature)
class PlanFeatureAdmin(admin.ModelAdmin):
    list_display = ("name", "display_order")
    search_fields = ("name", "description")
    list_editable = ("display_order",)
    ordering = ("display_order",)

@admin.register(UserPlan)
class UserPlanAdmin(admin.ModelAdmin):
    list_display = ("user", "plan", "activated_at", "expires_at", "is_active")
    search_fields = ("user__username", "plan__name")
    list_filter = ("is_active", "plan")
