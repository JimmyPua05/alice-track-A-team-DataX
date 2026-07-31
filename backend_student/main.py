"""
Track A - Energy Demand Forecasting backend (STUDENT scaffold).

Goal of this session: reload the exported model and serve it through FastAPI,
with Pydantic input validation. The app object, CORS and /health are given.
Fill the three endpoint TODOs.

Run:
    ../.venv/bin/python -m uvicorn main:app --reload --port 8000
    open http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI, UploadFile, File, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from schemas import ModelInfo, ForecastResponse, OptimizeRequest, OptimizeResponse
from services.forecasting import model_info, run_forecast, load_model
from services.preprocessing import read_energy_csv
from services.optimization import optimize_mix

app = FastAPI(title="Track A - Energy Demand Forecasting API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@app.get("/health")
def health():
    try:
        info = model_info()
        return {"status": "ok", "model_loaded": True, "model_name": info["model_name"]}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Model not available: {exc}")


@app.get("/model-info", response_model=ModelInfo)
def get_model_info():
    try:
        return model_info()
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Model info unavailable: {exc}")


@app.post("/forecast", response_model=ForecastResponse)
async def forecast(
    file: UploadFile = File(...),
    last_hours: int | None = Query(None, ge=1, le=744),
):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are accepted")

    try:
        raw = await file.read()
        energy = read_energy_csv(raw)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

    try:
        result = run_forecast(energy, last_hours=last_hours)
        return result
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {e}")


@app.post("/optimize", response_model=OptimizeResponse)
def optimize(req: OptimizeRequest):
    try:
        result = optimize_mix(
            demand=req.demand,
            carbon_limit=req.carbon_limit,
            renewable_min=req.renewable_min,
            capacities=req.capacities,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.on_event("startup")
def _warm():
    try:
        load_model()
        print("Model loaded successfully on startup.")
    except Exception as e:
        print(f"WARNING: Failed to load model on startup: {e}")