# Account & Plan Modules - Implementation Summary

## Overview

Created two new modules for user account settings and plan management, with the Profile model renamed to Account.

## Changes Made

### 1. Model Changes

- **Renamed:** `Profile` model → `Account` model
- **Location:** `core/models/profile.py`
- **New field:** `language_preference` (choices: 'en' or 'th')
- **Database:** Keeps the same `core_profile` table (no data migration needed)
- **Migration:** `0016_account_delete_profile.py`

### 2. Account Module (`/v1/account/`)

**Location:** `core/modules/account/`

#### Endpoints:

- **GET** `/v1/account/me/` - Get account settings (username, email, language preference, current plan)
- **PATCH** `/v1/account/me/` - Update language preference

#### Features:

- Shows current plan information (name, price, description)
- Manages language preference (English or Thai)
- Auto-creates account if it doesn't exist

### 3. Plan Module (`/v1/plan/`)

**Location:** `core/modules/plan/`

#### Endpoints:

- **GET** `/v1/plan/available/` - List all available plans
- **GET** `/v1/plan/current/` - Get user's current plan with details
- **POST** `/v1/plan/upgrade/` - Upgrade to a new plan

#### Features:

- Lists active plans with features and pricing
- Shows user's current plan with start date
- Plan upgrade with placeholder for payment processor
- Ready for payment integration (Stripe, etc.)

## API Examples

### Get Account Settings

```bash
GET /v1/account/me/
Authorization: Bearer <token>

Response:
{
  "id": 1,
  "username": "kevin",
  "email": "kevin@example.com",
  "language_preference": "en",
  "is_email_verified": true,
  "current_plan": {
    "id": 1,
    "name": "Starter",
    "price": "0.00",
    "description": "Free plan"
  }
}
```

### Update Language Preference

```bash
PATCH /v1/account/me/
Authorization: Bearer <token>
Content-Type: application/json

{
  "language_preference": "th"
}
```

### Get Available Plans

```bash
GET /v1/plan/available/
Authorization: Bearer <token>

Response:
[
  {
    "id": 1,
    "name": "Starter",
    "description": "Free plan",
    "price": "0.00",
    "is_active": true,
    "features": ["Weekly notifications", "Monthly notifications"]
  },
  {
    "id": 2,
    "name": "Growth",
    "description": "Professional plan",
    "price": "29.99",
    "is_active": true,
    "features": ["Daily notifications", "Weekly notifications", "Monthly notifications"]
  }
]
```

### Upgrade Plan

```bash
POST /v1/plan/upgrade/
Authorization: Bearer <token>
Content-Type: application/json

{
  "plan_id": 2,
  "payment_method": "credit_card",  // Optional - for future use
  "payment_token": "tok_xxx"         // Optional - for future use
}

Response:
{
  "message": "Successfully upgraded from Starter to Growth",
  "plan": {
    "id": 1,
    "user": 4,
    "username": "kevin",
    "plan": 2,
    "plan_details": {
      "id": 2,
      "name": "Growth",
      "description": "Professional plan",
      "price": "29.99",
      "is_active": true,
      "features": ["Daily notifications", "Weekly notifications", "Monthly notifications"]
    },
    "activated_at": "2025-11-10T00:50:00Z"
  },
  "payment_status": "pending_implementation"
}
```

## Module Structure

```
core/modules/account/
├── __init__.py
├── serializers.py      # AccountSerializer, AccountUpdateSerializer
├── views.py            # AccountViewSet
└── urls.py             # URL patterns

core/modules/plan/
├── __init__.py
├── serializers.py      # PlanSerializer, UserPlanSerializer, PlanUpgradeSerializer
├── views.py            # PlanViewSet
└── urls.py             # URL patterns
```

## Migration Status

✅ Migration applied: `0016_account_delete_profile`

- Renamed Profile → Account
- Added language_preference field
- Updated user relation to use 'account' related_name

## Backwards Compatibility

- `Profile` alias maintained in `core/models/__init__.py`
- Existing code using `user.profile` will still work
- New code should use `user.account`

## Next Steps (Future)

1. **Payment Integration:**

   - Add Stripe/PayPal integration in `plan/views.py`
   - Replace `payment_status: "pending_implementation"` with actual payment processing
   - Add webhook handlers for payment confirmations

2. **Plan Features:**

   - Add more detailed plan features (storage limits, API rate limits, etc.)
   - Implement plan downgrade logic
   - Add billing history

3. **Account Features:**
   - Add avatar/profile picture
   - Add timezone preference
   - Add notification preferences

## Testing

```bash
# Check system
python manage.py check

# Create migration (already done)
python manage.py makemigrations

# Apply migration (already done)
python manage.py migrate

# Start server
python manage.py runserver
```

## URLs Added to core/urls.py

```python
path('account/', include('core.modules.account.urls')),
path('plan/', include('core.modules.plan.urls')),
```
