# API Stage
FROM python:3.11-slim as api

ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install build deps for some packages, then clean up apt caches
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential gcc libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements-api.txt /app/requirements-api.txt

RUN pip install --upgrade pip \
    && pip install --no-cache-dir -r /app/requirements-api.txt

COPY . /app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]


# Celery Worker Stage
FROM python:3.11-slim as celery

ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install build deps for some packages, then clean up apt caches
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential gcc libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements-celery.txt /app/requirements-celery.txt

RUN pip install --upgrade pip \
    && pip install --no-cache-dir -r /app/requirements-celery.txt

COPY . /app

CMD ["celery", "-A", "app.celery_app.celery_app", "worker", "--loglevel=info", "--concurrency=1"]
