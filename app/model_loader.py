# app/model_loader.py



import os
import joblib

# 1. Get the dynamic absolute path to the 'app' directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 2. Build the correct paths pointing inside the 'app' folder
MODEL_PATH = os.path.join(BASE_DIR, "xgb_ovr_model.pkl")
MLB_PATH = os.path.join(BASE_DIR, "multilabel_binarizer.pkl")
FEATURES_PATH = os.path.join(BASE_DIR, "feature_columns.pkl")

# 3. Load your files using the safe absolute paths
model = joblib.load(MODEL_PATH)
mlb = joblib.load(MLB_PATH)
feature_columns = joblib.load(FEATURES_PATH)

"""
import joblib
model = joblib.load("xgb_ovr_model.pkl")
mlb = joblib.load("multilabel_binarizer.pkl")
feature_columns = joblib.load("feature_columns.pkl")
"""