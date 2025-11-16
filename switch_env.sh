#!/bin/bash

if [ "$1" == "prod" ] || [ "$1" == "production" ]; then
    echo "Switching to PRODUCTION environment"
    export DJANGO_ENV=production
elif [ "$1" == "dev" ] || [ "$1" == "development" ]; then
    echo "Switching to DEVELOPMENT environment"
    export DJANGO_ENV=development
else
    echo "Usage: ./switch_env.sh [dev|prod]"
    exit 1
fi

# Print active environment
echo "Active environment: $DJANGO_ENV"
echo "Using .env.$DJANGO_ENV file"