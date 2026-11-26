#!/usr/bin/env bash
# exit on error
set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate

# Create / update superuser from env vars (safe to run on every deploy)
python manage.py ensure_superuser

echo "==> Build completed successfully"
