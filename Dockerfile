# Stage 1: Build Stage (for dependencies)
FROM python:3.13-slim as python_build

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    gcc \
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONUNBUFFERED 1

WORKDIR /usr/src/app

# Install Python dependencies from requirements.txt
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: Final/Runtime Stage
FROM python:3.13-slim

# Install runtime system dependencies (netcat for entrypoint.sh)
RUN apt-get update && apt-get install -y \
    libpq5 \
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /usr/src/app

# Copy Python packages from the build stage
COPY --from=python_build /usr/local/lib/python3.13/site-packages /usr/local/lib/python3.13/site-packages

# Copy app code and the startup script
COPY . .
COPY entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/entrypoint.sh

EXPOSE 8000

# Set the entrypoint to run the migration logic first
ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]

# The CMD runs after the entrypoint script completes
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]