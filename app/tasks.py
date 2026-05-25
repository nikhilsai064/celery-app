# app/tasks.py

import pandas as pd
from app.celery_app import celery_app
from app.model_loader import model, mlb, feature_columns

@celery_app.task(name="predict_batch")
def predict_batch(records):
    df = pd.DataFrame(records)

    df = df[feature_columns]

    predictions = model.predict(df)
    probabilities = model.predict_proba(df)

    predicted_labels = mlb.inverse_transform(predictions)

    results = []

    for i, labels in enumerate(predicted_labels):
        label_scores = {}

        for j, class_name in enumerate(mlb.classes_):
            label_scores[class_name] = float(probabilities[i][j])

        results.append({
            "record_index": i,
            "predicted_labels": list(labels),
            "label_probabilities": label_scores
        })

    return {
        "total_records": len(records),
        "results": results
    }