#!/bin/sh
set -e

ENV_MODE=${DJANGO_ENV:-production}
echo "Starting Django application in ${ENV_MODE} mode..."

echo "Starting Django application setup..."
python manage.py collectstatic --noinput
echo "Static files collected successfully."

echo "Running database migrations..."
python manage.py migrate
echo "Migrations completed successfully."

echo "Starting Gunicorn server with debug logging..."
exec gunicorn backend.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 2 \
    --timeout 120 \
    --log-level debug \
    --access-logfile - \
    --error-logfile - 
