# app/main.py

from fastapi import FastAPI
from app.schemas import BatchPredictionRequest
from app.tasks import predict_batch
from celery.result import AsyncResult
from app.celery_app import celery_app

app = FastAPI(
    title="XGBoost MultiLabel Prediction API",
    version="1.0"
)

@app.get("/")
def home():
    return {"message": "XGBoost OneVsRest MultiLabel Prediction API is running"}

@app.post("/predict/batch")
def submit_batch_prediction(request: BatchPredictionRequest):
    records = [record.dict() for record in request.records]

    task = predict_batch.delay(records)

    return {
        "message": "Prediction job submitted",
        "task_id": task.id,
        "total_records": len(records)
    }

@app.get("/predict/status/{task_id}")
def get_prediction_status(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)

    return {
        "task_id": task_id,
        "status": task_result.status,
        "ready": task_result.ready()
    }

@app.get("/predict/result/{task_id}")
def get_prediction_result(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)

    if not task_result.ready():
        return {
            "task_id": task_id,
            "status": task_result.status,
            "message": "Prediction still running"
        }

    return {
        "task_id": task_id,
        "status": task_result.status,
        "result": task_result.result
    }