#!/bin/bash
# Usage: ./upload_env_to_github.sh path/to/.env REPO
# Example: ./upload_env_to_github.sh .env KotoForge/pr_system

ENV_FILE="$1"
REPO="$2"

if [ ! -f "$ENV_FILE" ]; then
  echo "Error: .env file not found!"
  exit 1
fi

# Loop through each line in .env
while IFS= read -r line || [ -n "$line" ]; do
  # Ignore empty lines and comments
  [[ "$line" =~ ^#.*$ ]] && continue
  [[ -z "$line" ]] && continue

  # Split into key and value
  KEY=$(echo "$line" | cut -d '=' -f1)
  VALUE=$(echo "$line" | cut -d '=' -f2-)

  echo "Setting secret $KEY ..."
  
  # Create or update secret
  gh secret set "$KEY" -b"$VALUE" -R "$REPO"
done < "$ENV_FILE"

echo "All secrets uploaded successfully!"
