# ⚡ Track A: Explainable Electricity Demand Forecasting Platform
**ESILV x ALICE ML Workshop | Faculty of AI, UTM**

An end-to-end AI decision-support system built to help energy engineers forecast power consumption, understand driver variables through Explainable AI (XAI), and optimize electricity generation mixes.

---

## 👥 Team Contribution Breakdown

| Team Member | Role & Component | Key Contributions | Internal Deadline |
| :--- | :--- | :--- | :--- |
| **Lavinia** | **Part 1: Notebooks & AI Modeling** | • Data cleaning, exploratory analysis & feature engineering<br>• Model training (Scikit-Learn/XGBoost) & SHAP explainability<br>• Exporting pre-trained `.joblib` model artifacts | **Tuesday** |
| **Arif** | **Part 2: FastAPI Backend Engine** | • REST API server development with FastAPI & Uvicorn<br>• Pydantic input validation contracts & automated inference<br>• Linear programming Energy-Mix Optimization module | **Wednesday** |
| **Jimmy** | **Part 3: Streamlit Web Dashboard** | • Modular, multi-page UI architecture (`pages/`, `components/`)<br>• Interactive Plotly charts & KPI visualization widgets<br>• HTTP networking & communication (`api_client.py`) | **Thursday** |

---

## 🏛️ Architecture Overview
* **`notebooks/`**: Experimental research, mathematical justification, training, and model serialization.
* **`backend_student/`**: Automated inference service (Port `8000`) that loads `.joblib` models without retraining.
* **`frontend_student/`**: Modular decision-support web dashboard (Port `8501`) connected directly to the backend.
* **Optional Advanced Module**: Integrated PuLP linear programming optimizer for cost/carbon generation planning.

---

## 🚀 Quickstart Guide (Reproducibility)

### 1. Install Dependencies
Ensure Python 3.10+ is active in your virtual environment (`.venv` or Conda):
```bash
pip install -r requirements.txt
```

### 2. Run the Platform (Requires 2 Terminals)

#### 🟢 Terminal 1: Start Backend Server
```bash
cd backend_student
python -m uvicorn main:app --reload --port 8000
```
* **API Documentation & Testing:** `http://localhost:8000/docs`

#### 🔵 Terminal 2: Start Frontend Dashboard
Open a **New Terminal** window while keeping Terminal 1 running:
```bash
cd frontend_student
streamlit run app.py
```
* **Interactive Dashboard:** `http://localhost:8501`

---
*Note: In alignment with clean engineering practices, raw dataset archives are git-ignored. The exported AI model (`forecasting_model.joblib`) is included in `models/` for immediate, zero-setup execution.*
