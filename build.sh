#!/usr/bin/env bash
# Render runs this file every time it builds the site.
# Stop at the first error so a broken build never goes live.
set -o errexit

# 1. Install the exact package versions in requirements.txt
pip install -r requirements.txt

# 2. Gather all CSS, JS, images and video into staticfiles/ for WhiteNoise to serve
python manage.py collectstatic --no-input

# 3. Create or update the database tables
python manage.py migrate

# 4. Load the projects and skills (safe to run every time)
python manage.py load_portfolio

# 5. Create your admin login from Render's environment variables
#    (DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_EMAIL, DJANGO_SUPERUSER_PASSWORD).
#    If that user already exists, skip this step instead of failing.
if [[ -n "${DJANGO_SUPERUSER_USERNAME:-}" ]]; then
  python manage.py createsuperuser --no-input || echo "Admin user already exists, skipping."
fi
