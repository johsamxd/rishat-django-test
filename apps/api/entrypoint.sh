#!/bin/bash

python manage.py makemigrations
python manage.py migrate --noinput
python manage.py collectstatic --noinput
python manage.py seed_items
python manage.py seed_discounts_taxes

python manage.py shell << EOF
from django.contrib.auth import get_user_model
User = get_user_model()

if not User.objects.filter(username="admin").exists():
    User.objects.create_superuser("admin", "admin@example.com", "admin")
    print("✓ Superuser created: admin / admin")
else:
    print("• Superuser already exists.")
EOF

gunicorn --workers 3 --timeout 300 src.wsgi:application --bind 0.0.0.0:8000
