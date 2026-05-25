[README.md](https://github.com/user-attachments/files/28229862/README.md)
# Celery + FastAPI XGBoost Prediction Service

This repository implements a FastAPI service that submits batch prediction jobs to Celery using Redis as the broker and result backend. The model loading and prediction logic are handled in `app/tasks.py` and `app/model_loader.py`.

## Project structure

- `app/`
  - `main.py` - FastAPI application entrypoint
  - `celery_app.py` - Celery application configuration
  - `tasks.py` - Celery task definitions
  - `model_loader.py` - loads the trained XGBoost model and label encoder
  - `schemas.py` - request/response Pydantic schemas
- `ml/` - data generation and training scripts
- `requirements.txt` - Python dependencies
- `pred.ipynb` - notebook with sample requests and examples
- `scripts/` - helper scripts

## Requirements

- Python 3.9+ (or compatible virtual environment)
- Redis
- Celery
- FastAPI
- Uvicorn

Install dependencies with:

```bash
pip install -r requirements.txt
```

## Redis (Docker)

Start Redis in Docker using:

```bash
docker run --name redis-celery -p 6379:6379 -d redis
```

This exposes Redis on `localhost:6379` and is the default broker/backend used by Celery.

## Run Celery worker

From the repository root, run:

```bash
celery -A app.celery_app.celery_app worker --loglevel=info -Ofair -c1 -P solo
```

This starts a single Celery worker using the app defined in `app/celery_app.py`.

## Run FastAPI

Start the API server on port `8001` with:

```bash
uvicorn app.main:app --reload --port 8001
```

The service will be available at:

- `http://127.0.0.1:8001/`
- `http://127.0.0.1:8001/docs` for the interactive Swagger UI

## API endpoints

- `GET /` - health check
- `POST /predict/batch` - submit a batch prediction job
- `GET /predict/status/{task_id}` - check Celery task status
- `GET /predict/result/{task_id}` - fetch the result after completion

## Notes

- If you change Redis configuration, set the `REDIS_URL` environment variable before starting Celery and the API.
- The default fastapi app uses `redis://localhost:6379/0`.

## run this before
- python ml/generate_data.py
- python ml/train_model.py
