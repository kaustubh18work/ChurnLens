"""Explainable scoring and retention intelligence for Telco Churn."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import cloudpickle
import numpy as np
import pandas as pd

from src.serving import inference

MODEL_DIR = Path(os.getenv("TELCO_MODEL_DIR", "/app/model"))
ROOT = Path(os.getenv("TELCO_PROJECT_ROOT", "/app"))


PROJECT_ROOT = Path(__file__).resolve().parents[2]

RUN_ID = "3b1a41221fc44548aed629fa42b762e0"

LOCAL_MODEL_DIR = (
    PROJECT_ROOT
    / "src"
    / "serving"
    / "model"
    / RUN_ID
    / "artifacts"
    / "model"
)

DOCKER_MODEL_DIR = Path("/app/model")


def _resolve_model_dir() -> Path:
    """Resolve the model location for both local development and Docker."""

    # Docker production path
    if (DOCKER_MODEL_DIR / "model.pkl").exists():
        return DOCKER_MODEL_DIR

    # Local development path
    if (LOCAL_MODEL_DIR / "model.pkl").exists():
        return LOCAL_MODEL_DIR

    raise FileNotFoundError(
        "XGBoost model not found.\n"
        f"Local:  {LOCAL_MODEL_DIR}\n"
        f"Docker: {DOCKER_MODEL_DIR}"
    )


MODEL_DIR = _resolve_model_dir()


def _find_model_pickle() -> Path:
    """Return the model.pkl corresponding to the resolved model directory."""

    model_path = MODEL_DIR / "model.pkl"

    if model_path.exists():
        return model_path

    raise FileNotFoundError(
        f"XGBoost model pickle not found: {model_path}"
    )

MODEL_PATH = _find_model_pickle()
with MODEL_PATH.open("rb") as fh:
    MODEL = cloudpickle.load(fh)


def _load_metadata() -> dict[str, Any]:
    candidates = [
        ROOT / "src/serving/model_metadata.json",
        ROOT / "model_metadata.json",
        Path(__file__).with_name("model_metadata.json"),
    ]
    for path in candidates:
        if path.exists():
            try:
                return json.loads(path.read_text(encoding="utf-8"))
            except Exception:
                pass
    return {"model": "XGBoost", "tracking": "MLflow", "threshold": 0.35, "metrics": {}}


METADATA = _load_metadata()
THRESHOLD = float(os.getenv("CHURN_THRESHOLD", METADATA.get("threshold", 0.35)))


def _transform(data: dict[str, Any]) -> pd.DataFrame:
    return inference._serve_transform(pd.DataFrame([data]))


def _risk_level(probability: float) -> str:
    if probability >= 0.80:
        return "Critical"
    if probability >= 0.60:
        return "High"
    if probability >= THRESHOLD:
        return "Medium"
    if probability >= 0.20:
        return "Watch"
    return "Low"


def _retention_action(probability: float) -> tuple[str, str]:
    if probability >= 0.80:
        return "Immediate retention intervention", "Prioritize proactive contact, service review and a targeted retention incentive."
    if probability >= 0.60:
        return "High-priority retention", "Engage the customer proactively and review contract, service quality and pricing options."
    if probability >= THRESHOLD:
        return "Targeted retention campaign", "Use proactive engagement and a targeted offer before churn risk increases."
    if probability >= 0.20:
        return "Monitor and engage", "Monitor the customer and maintain service quality with normal engagement."
    return "Maintain relationship", "Customer currently shows low churn risk; continue normal service and engagement."


def _pretty_feature(name: str) -> str:
    return name.replace("_", " · ").replace("No ", "No ").strip().title()


def explain_customer(data: dict[str, Any], top_n: int = 6) -> dict[str, Any]:
    X = _transform(data)
    probability = float(MODEL.predict_proba(X)[:, 1][0])
    prediction = int(probability >= THRESHOLD)

    positive: list[dict[str, Any]] = []
    negative: list[dict[str, Any]] = []
    base_value = None
    warning = None

    try:
        import shap
        explainer = shap.TreeExplainer(MODEL)
        shap_values = explainer.shap_values(X)
        if isinstance(shap_values, list):
            shap_values = shap_values[1]
        row = np.asarray(shap_values)[0]
        pairs = sorted(zip(X.columns, row), key=lambda item: abs(float(item[1])), reverse=True)
        for feature, impact in pairs[:top_n * 2]:
            item = {
                "feature": _pretty_feature(feature),
                "feature_raw": feature,
                "impact": round(float(impact), 5),
                "direction": "increases churn risk" if impact > 0 else "reduces churn risk",
            }
            if impact > 0 and len(positive) < top_n:
                positive.append(item)
            elif impact < 0 and len(negative) < top_n:
                negative.append(item)
            if len(positive) >= top_n and len(negative) >= top_n:
                break
        base = explainer.expected_value
        base_value = float(np.asarray(base).reshape(-1)[-1])
    except Exception as exc:
        warning = str(exc)

    return {
        "prediction": "Likely to churn" if prediction else "Not likely to churn",
        "churn_prediction": prediction,
        "churn_probability": round(probability, 4),
        "risk_level": _risk_level(probability),
        "threshold": THRESHOLD,
        "top_risk_factors": positive,
        "protective_factors": negative,
        "shap_base_value": base_value,
        **({"explainability_warning": warning} if warning else {}),
    }


def score_customer(data: dict[str, Any]) -> dict[str, Any]:
    result = explain_customer(data)
    priority, recommendation = _retention_action(result["churn_probability"])
    result["retention_priority"] = priority
    result["recommendation"] = recommendation
    return result


def model_info() -> dict[str, Any]:
    info = dict(METADATA)
    info["threshold"] = THRESHOLD
    info["model_path"] = str(MODEL_PATH)
    info["feature_count"] = len(getattr(inference, "FEATURE_COLS", []))
    return info


def batch_score(df: pd.DataFrame) -> pd.DataFrame:
    required = [
        "gender", "SeniorCitizen", "Partner", "Dependents", "PhoneService", "MultipleLines",
        "InternetService", "OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport",
        "StreamingTV", "StreamingMovies", "Contract", "PaperlessBilling", "PaymentMethod",
        "tenure", "MonthlyCharges", "TotalCharges",
    ]
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")

    # Batch path deliberately avoids SHAP per row: SHAP is for local explanations,
    # while portfolio scoring should remain fast.
    transformed = inference._serve_transform(df[required].copy())
    probabilities = MODEL.predict_proba(transformed)[:, 1]

    outputs = []
    for probability in probabilities:
        probability = float(probability)
        prediction = int(probability >= THRESHOLD)
        level = _risk_level(probability)
        priority, recommendation = _retention_action(probability)
        outputs.append({
            "churn_prediction": prediction,
            "prediction": "Likely to churn" if prediction else "Not likely to churn",
            "churn_probability": round(probability, 4),
            "risk_level": level,
            "retention_priority": priority,
            "recommendation": recommendation,
        })
    return pd.concat([df.reset_index(drop=True), pd.DataFrame(outputs)], axis=1)
