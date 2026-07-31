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
    os.environ.get("WEATHER_PATH", BACKEND_DIR / "artifacts") / "weather_hourly.csv"
)

TARGET = "total load actual"
REFERENCE = "total load forecast"

FEATURES = [
    "hour",
    "day_of_week",
    "month",
    "is_weekend",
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
    "biomass": {"cost": 80, "emissions": 50, "capacity": 500, "renewable": True},
    "brown_coal": {"cost": 30, "emissions": 900, "capacity": 5000, "renewable": False},
    "gas": {"cost": 60, "emissions": 400, "capacity": 3000, "renewable": False},
    "hard_coal": {"cost": 40, "emissions": 800, "capacity": 4000, "renewable": False},
    "hydro": {"cost": 20, "emissions": 0, "capacity": 2000, "renewable": True},
    "nuclear": {"cost": 50, "emissions": 0, "capacity": 3000, "renewable": False},
    "solar": {"cost": 15, "emissions": 0, "capacity": 1000, "renewable": True},
    "wind": {"cost": 20, "emissions": 0, "capacity": 1500, "renewable": True},
}
PRESSURE_BOUNDS = (870, 1085)
WIND_BOUNDS = (0, 40)