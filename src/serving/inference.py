
"""
Production inference pipeline for Telco Customer Churn.

The serving pipeline intentionally mirrors the training feature-engineering
logic and uses the production MLflow model packaged inside this repository.
"""

from pathlib import Path
import os
from typing import Any

import mlflow
import pandas as pd


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DOCKER_ROOT = Path("/app")

ROOT = (
    DOCKER_ROOT
    if DOCKER_ROOT.exists() and (DOCKER_ROOT / "src").exists()
    else PROJECT_ROOT
)

MODEL_DIR_ENV = os.getenv("TELCO_MODEL_DIR")

if MODEL_DIR_ENV:
    MODEL_DIR = Path(MODEL_DIR_ENV)
elif (DOCKER_ROOT / "model").exists():
    MODEL_DIR = DOCKER_ROOT / "model"
else:
    MODEL_DIR = (
        PROJECT_ROOT
        / "src"
        / "serving"
        / "model"
        / "3b1a41221fc44548aed629fa42b762e0"
        / "artifacts"
        / "model"
    )


# ---------------------------------------------------------------------------
# Model configuration
# ---------------------------------------------------------------------------

CHURN_THRESHOLD = 0.35

NUMERIC_COLS = [
    "tenure",
    "MonthlyCharges",
    "TotalCharges",
]

BINARY_MAP = {
    "gender": {"Female": 0, "Male": 1},
    "Partner": {"No": 0, "Yes": 1},
    "Dependents": {"No": 0, "Yes": 1},
    "PhoneService": {"No": 0, "Yes": 1},
    "PaperlessBilling": {"No": 0, "Yes": 1},
}


# ---------------------------------------------------------------------------
# Load model
# ---------------------------------------------------------------------------

if not MODEL_DIR.exists():
    raise FileNotFoundError(
        f"Model directory not found: {MODEL_DIR}"
    )

try:
    model = mlflow.pyfunc.load_model(str(MODEL_DIR))
except Exception as exc:
    raise RuntimeError(
        f"Failed to load MLflow model from {MODEL_DIR}: {exc}"
    ) from exc


# ---------------------------------------------------------------------------
# Load feature schema
# ---------------------------------------------------------------------------

FEATURE_FILE = MODEL_DIR.parent / "feature_columns.txt"

if not FEATURE_FILE.exists():
    raise FileNotFoundError(
        f"Feature schema not found: {FEATURE_FILE}"
    )

with FEATURE_FILE.open() as f:
    FEATURE_COLS = [line.strip() for line in f if line.strip()]


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

VALID_VALUES = {
    "gender": {"Male", "Female"},
    "Partner": {"Yes", "No"},
    "Dependents": {"Yes", "No"},
    "PhoneService": {"Yes", "No"},
    "MultipleLines": {"Yes", "No", "No phone service"},
    "InternetService": {"DSL", "Fiber optic", "No"},
    "OnlineSecurity": {"Yes", "No", "No internet service"},
    "OnlineBackup": {"Yes", "No", "No internet service"},
    "DeviceProtection": {"Yes", "No", "No internet service"},
    "TechSupport": {"Yes", "No", "No internet service"},
    "StreamingTV": {"Yes", "No", "No internet service"},
    "StreamingMovies": {"Yes", "No", "No internet service"},
    "Contract": {"Month-to-month", "One year", "Two year"},
    "PaperlessBilling": {"Yes", "No"},
    "PaymentMethod": {
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)",
    },
}


def _validate_categories(df: pd.DataFrame) -> None:
    """Reject unsupported categorical values instead of silently coercing."""

    errors = []

    for column, allowed in VALID_VALUES.items():
        if column not in df.columns:
            continue

        value = str(df[column].iloc[0]).strip()

        if value not in allowed:
            errors.append(
                f"{column}={value!r}; expected one of {sorted(allowed)}"
            )

    if errors:
        raise ValueError(
            "Invalid categorical input: " + "; ".join(errors)
        )


# ---------------------------------------------------------------------------
# Feature transformation
# ---------------------------------------------------------------------------

def _serve_transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    Transform raw customer data into the exact training feature schema.
    """

    df = df.copy()
    df.columns = df.columns.str.strip()

    _validate_categories(df)

    # Numeric preprocessing
    for column in NUMERIC_COLS:
        if column in df.columns:
            df[column] = pd.to_numeric(
                df[column],
                errors="coerce",
            ).fillna(0)

    # Binary encoding
    for column, mapping in BINARY_MAP.items():
        if column in df.columns:
            df[column] = (
                df[column]
                .astype(str)
                .str.strip()
                .map(mapping)
            )

            if df[column].isna().any():
                raise ValueError(
                    f"Unable to encode binary feature: {column}"
                )

            df[column] = df[column].astype(int)

    # One-hot encode remaining categorical columns.
    object_columns = [
        column
        for column in df.select_dtypes(include=["object"]).columns
    ]

    if object_columns:
        df = pd.get_dummies(
            df,
            columns=object_columns,
            drop_first=True,
        )

    # Convert booleans to integers.
    boolean_columns = df.select_dtypes(include=["bool"]).columns

    if len(boolean_columns) > 0:
        df[boolean_columns] = df[boolean_columns].astype(int)

    # Exact training schema and order.
    df = df.reindex(
        columns=FEATURE_COLS,
        fill_value=0,
    )

    return df


# ---------------------------------------------------------------------------
# Prediction
# ---------------------------------------------------------------------------

def predict(input_dict: dict[str, Any]) -> dict[str, Any]:
    """
    Predict churn probability and business risk for one customer.
    """

    df = pd.DataFrame([input_dict])

    X = _serve_transform(df)

    try:
        probabilities = model.predict(X)
    except Exception as exc:
        raise RuntimeError(
            f"Model prediction failed: {exc}"
        ) from exc

    # The MLflow pyfunc model exposes sklearn predict().
    # We need probability, so access the underlying sklearn model.
    try:
        sklearn_model = model._model_impl.sklearn_model
        probability = float(
            sklearn_model.predict_proba(X)[0, 1]
        )
    except Exception as exc:
        raise RuntimeError(
            f"Unable to obtain churn probability from model: {exc}"
        ) from exc

    prediction = int(probability >= CHURN_THRESHOLD)

    if prediction == 1:
        prediction_label = "Likely to churn"
    else:
        prediction_label = "Not likely to churn"

    if probability >= 0.70:
        risk_level = "High"
    elif probability >= CHURN_THRESHOLD:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "prediction": prediction_label,
        "churn_prediction": prediction,
        "churn_probability": round(probability, 4),
        "risk_level": risk_level,
        "threshold": CHURN_THRESHOLD,
    }
