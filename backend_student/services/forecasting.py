"""
Forecasting service (STUDENT scaffold).

The backend RELOADS the exported model, it never retrains. Fill the three TODOs:
load the artifact, run model.predict, and package the result.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import pandas as pd
import numpy as np
import joblib
from functools import lru_cache
from config import MODEL_PATH, FEATURES, TARGET, REFERENCE
from services.preprocessing import build_features, read_energy_csv


@lru_cache(maxsize=1)
def load_model():
    artifact = joblib.load(MODEL_PATH)
    if isinstance(artifact, dict):
        model = artifact.get("model")
        if model is None:
            raise RuntimeError("Model file is dict but missing 'model' key")
    else:
        model = artifact
    return model


def model_info():
    model = load_model()
    return {
        "model_name": model.__class__.__name__,
        "horizon": "t+24 (day-ahead)",
        "features": len(FEATURES),
        "artifact_loaded": True,
    }


def _metrics(actual, predicted):
    mask = ~np.isnan(actual) & ~np.isnan(predicted)
    if not mask.any():
        return {"mae": None, "rmse": None, "mape": None}
    actual_clean = np.array(actual)[mask]
    pred_clean = np.array(predicted)[mask]
    mae = np.mean(np.abs(actual_clean - pred_clean))
    rmse = np.sqrt(np.mean((actual_clean - pred_clean) ** 2))
    mape = np.mean(np.abs((actual_clean - pred_clean) / actual_clean)) * 100
    return {
        "mae": float(mae),
        "rmse": float(rmse),
        "mape": float(mape),
    }


def split_ready_rows(feat: pd.DataFrame):
    ready = feat.dropna(subset=FEATURES, how='all').copy()
    n_dropped = len(feat) - len(ready)
    return ready, n_dropped


def run_forecast(energy: pd.DataFrame, last_hours: int | None = None) -> dict:
    feat = build_features(energy)
    ready, n_warmup = split_ready_rows(feat)
    if ready.empty:
        raise ValueError("No hour has enough history (need >= 168 h) to forecast.")

    ready = ready.sort_values("time")
    if last_hours:
        ready = ready.tail(int(last_hours))

    model = load_model()

    X = ready[FEATURES].fillna(0).values
    preds = model.predict(X)

    actual = ready[TARGET].where(~ready["target_missing"])
    reference = ready[REFERENCE] if REFERENCE in ready else pd.Series(np.nan, index=ready.index)
    naive = ready["load_lag_24"] if "load_lag_24" in ready else pd.Series(np.nan, index=ready.index)

    metrics = {}
    if actual.notna().any():
        metrics["model"] = _metrics(actual, preds)
        metrics["naive_yesterday"] = _metrics(actual, naive)
        if reference.notna().any():
            metrics["reference"] = _metrics(actual, reference)

    return {
        "model_name": model.__class__.__name__,
        "horizon": "t+24 (day-ahead)",
        "n_hours": int(len(ready)),
        "warmup_hours_dropped": int(n_warmup),
        "timestamps": [t.isoformat() for t in ready["time"]],
        "predictions": [round(float(p), 2) for p in preds],
        "actual": [None if pd.isna(v) else round(float(v), 2) for v in actual],
        "reference": [None if pd.isna(v) else round(float(v), 2) for v in reference],
        "naive_yesterday": [None if pd.isna(v) else round(float(v), 2) for v in naive],
        "peak_demand": float(ready[TARGET].max()) if ready[TARGET].notna().any() else 0.0,
        "average_demand": float(ready[TARGET].mean()) if ready[TARGET].notna().any() else 0.0,
        "metrics": metrics,
    }