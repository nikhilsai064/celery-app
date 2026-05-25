# app/celery_app.py
from celery import Celery
import os

REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://localhost:6379/0"
)

celery_app = Celery(
    "xgb_prediction_worker",
    broker=REDIS_URL,
    backend=REDIS_URL
)

# Tell Celery to look for 'tasks.py' inside the 'app' directory
celery_app.autodiscover_tasks(["app"])