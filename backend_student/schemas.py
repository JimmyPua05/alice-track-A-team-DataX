"""
Pydantic models: the typed contract of the API (STUDENT scaffold).

FastAPI uses these to validate inputs and auto-document every endpoint at /docs.
`ModelInfo` is given as a worked example. Fill the others.
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, List

class ModelInfo(BaseModel):
    model_name: str
    horizon: str
    features: int
    artifact_loaded: bool

class Metric(BaseModel):
    mae: Optional[float] = None
    rmse: Optional[float] = None
    mape: Optional[float] = None

class ForecastResponse(BaseModel):
    model_name: str
    horizon: str
    n_hours: int
    warmup_hours_dropped: int
    timestamps: List[str]
    predictions: List[float]
    actual: List[Optional[float]]
    reference: List[Optional[float]]
    naive_yesterday: List[Optional[float]]
    peak_demand: float
    average_demand: float
    metrics: Dict[str, Metric] = Field(default_factory=dict)

class OptimizeRequest(BaseModel):
    demand: float = Field(..., gt=0)
    carbon_limit: Optional[float] = Field(None, gt=0)
    renewable_min: Optional[float] = Field(None, ge=0, le=1)
    capacities: Optional[Dict[str, float]] = None

class OptimizeResponse(BaseModel):
    feasible: bool
    message: str
    allocation: List[dict] = []
    total_cost: Optional[float] = None
    total_emissions: Optional[float] = None
    renewable_share: Optional[float] = None
    demand: Optional[float] = None