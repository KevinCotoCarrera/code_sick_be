Here's the updated `README.md` with the new section for setting environment variables on Fly.io:

---

````markdown
# Django Backend Starter

This project provides a minimal Django backend with basic authentication impklemented.

## ✅ Setup Instructions

Follow these steps to get the project running locally:

### 1. Clone the repository

```bash
git clone https://github.com/KotoForge/django_auth_template
cd django_auth_template
```
````

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv    # On Windows: python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 3. Install project dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up Neon; or any postgress db and mailgun

Same as creator:

- Set up a new db in Neon
- Touch Connect and fill the .env.example:

```bash
DB_NAME=yourdb
DB_USER=db_owner
DB_PASSWORD=strong_password
DB_HOST=your-favorite-host.neon.tech
```

- Set up a free tier Mailgun account(100 mails per day)
- Fill email settings in .env.example:

```bash
MAILGUN_API_KEY=yourgunkey
MAILGUN_DOMAIN=yourgundomain
```

### 5. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a superuser (optional, for admin access)

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Visit [http://127.0.0.1:8000](http://127.0.0.1:8000) to access the application.

---

## ⚒️ Project Features

- Django project with basic structure
- User authentication system:

  - Login
  - Logout
  - Registration

- Pre-configured development settings
- SQLite database by default

---

## 📝 Notes

- Default login URL: `/login/`
- Admin panel available at `/admin/`
- Make sure to set your own `SECRET_KEY` in `settings.py` before deploying to production.

---

## 📦 Requirements

- Python 3.9+
- pip

---

## 💡 License

MIT License

---

## 🚀 Setting Environment Variables on GitHub

To securely upload all your environment variables from your local `.env` file to your GitHub repository as secrets, use:

```bash
./upload_env_to_github.sh .env KotoForge/pr_system
```

This command will read each line from your `.env` file and set it as a GitHub secret. Your GitHub Actions workflows will then have access to these variables in CI/CD pipelines.

- You only need to do this once per repository (or whenever you change your `.env`).
- Make sure you have the proper GitHub permissions for the repository.

---

Want me to include example `.gitignore` or file structure too? Just say so.

```

```

Deploy: 1,
