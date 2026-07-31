"""
Central configuration for the Track A forecasting backend.

This uses the 19 ENGINEERED features that the model was trained on.
"""
from pathlib import Path
import os

BACKEND_DIR = Path(__file__).resolve().parent
REPO_ROOT = BACKEND_DIR.parent

MODEL_PATH = Path(
    os.environ.get("MODEL_PATH", REPO_ROOT / "models") / "forecasting_model.joblib"
)

WEATHER_PATH = Path(
    os.environ.get("WEATHER_PATH", BACKEND_DIR / "artifacts") / "weather_hourly"
)

TARGET = "total load actual"
REFERENCE = "total load forecast"

FEATURES = [
    "hour",
    "day_of_week",
    "month",
    "weekend",
    "hour_sin",
    "hour_cos",
    "dow_sin",
    "dow_cos",
    "month_sin",
    "month_cos",
    "load_lag_24",
    "load_lag_48",
    "load_lag_168",
    "load_roll_mean_24",
    "load_roll_std_24",
    "load_roll_mean_168",
    "temp",
    "humidity",
    "wind_speed",
]

WEATHER_FEATURES = ["temp", "humidity", "wind_speed"]

# Energy mix optimization parameters (for the advanced module)
ENERGY_SOURCES = {
    "biomass": {"cost": 80, "emissions": 50, "capacity": 500},
    "brown_coal": {"cost": 30, "emissions": 900, "capacity": 5000},
    "gas": {"cost": 60, "emissions": 400, "capacity": 3000},
    "hard_coal": {"cost": 40, "emissions": 800, "capacity": 4000},
    "hydro": {"cost": 20, "emissions": 0, "capacity": 2000},
    "nuclear": {"cost": 50, "emissions": 0, "capacity": 3000},
    "solar": {"cost": 15, "emissions": 0, "capacity": 1000},
    "wind": {"cost": 20, "emissions": 0, "capacity": 1500},
}