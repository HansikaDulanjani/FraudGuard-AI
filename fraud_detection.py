
import os
import joblib
import numpy as np
import pandas as pd

# Project paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "fraud_detection_model.pkl")
FEATURE_PATH = os.path.join(BASE_DIR, "models", "feature_columns.pkl")


def load_model():
    """Load the trained Random Forest model and feature columns."""

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("Fraud detection model not found.")

    if not os.path.exists(FEATURE_PATH):
        raise FileNotFoundError("Feature columns file not found.")

    model = joblib.load(MODEL_PATH)
    feature_columns = joblib.load(FEATURE_PATH)

    return model, feature_columns


def validate_data(df, feature_columns):
    """Validate uploaded transaction data."""

    if df.empty:
        raise ValueError("The uploaded file contains no transactions.")

    # Remove target column if present (not used for prediction)
    data = df.drop(columns=["Class"], errors="ignore").copy()

    missing_columns = [
        col for col in feature_columns if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {', '.join(missing_columns)}"
        )

    # Keep the exact feature order used during training
    data = data[feature_columns]

    # Ensure all features are numeric
    for col in feature_columns:
        data[col] = pd.to_numeric(data[col], errors="coerce")

    if data.isnull().any().any():
        raise ValueError(
            "The file contains missing or non-numeric values."
        )

    if not np.isfinite(data.to_numpy(dtype=float)).all():
        raise ValueError("The file contains infinite or invalid values.")

    return data


def predict_transactions(df):
    """Predict fraudulent transactions and assign risk levels."""

    model, feature_columns = load_model()

    data = validate_data(df, feature_columns)

    probabilities = model.predict_proba(data)[:, 1]

    results = df.copy()

    results["Fraud Probability (%)"] = np.round(
        probabilities * 100, 2
    )

    results["Prediction"] = np.where(
        probabilities >= 0.5,
        "Fraud",
        "Legitimate"
    )

    results["Risk Score"] = np.round(probabilities * 100, 2)

    results["Risk Level"] = pd.cut(
        results["Risk Score"],
        bins=[-1, 39, 69, 100],
        labels=["Low", "Medium", "High"]
    )

    return results