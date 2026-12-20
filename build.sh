#!/usr/bin/env bash
# Script de construcción que ejecuta Render en cada despliegue
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
