#!/bin/bash
set -e

if [ ! -f .env ]; then
  echo ".env file not found!"
  exit 1
fi

# Export each line in .env and send to flyctl
while IFS='=' read -r key value; do
  # skip empty lines and comments
  if [[ -n "$key" && "$key" != \#* ]]; then
    echo "Setting $key..."
    flyctl secrets set "$key=$value" --stage
  fi
done < .env

# Final commit
flyctl secrets set $(grep -v '^#' .env | xargs)
echo "All secrets have been set."
