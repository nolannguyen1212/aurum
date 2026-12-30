#!/bin/sh
set -e

python manage.py migrate --noinput
python manage.py seed_menu
python manage.py ensure_superuser
python manage.py collectstatic --noinput

exec daphne -b 0.0.0.0 -p "${PORT:-8080}" aurum.asgi:application
