#!/bin/sh

# The script waits for the external DB to be reachable via $DB_HOST:$DB_PORT
echo "Waiting for external PostgreSQL at $DB_HOST:$DB_PORT..."
# Netcat check: runs until the connection is established
while ! nc -z $DB_HOST $DB_PORT; do
  sleep 1
done
echo "PostgreSQL started. Running migrations..."

# Run Django Migrations
python manage.py migrate --noinput

echo "Starting Django server..."
# Execute the final command (CMD from Dockerfile or docker-compose.yml)
exec "$@"