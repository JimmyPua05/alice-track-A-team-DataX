# ALICE Track A - Team DataX
# ⚡ Track A: Explainable Electricity Demand Forecasting Platform

**ESILV x ALICE Applied AI ML Workshop**  
**Faculty of Artificial Intelligence, Universiti Teknologi Malaysia (UTM)**

---

## 📌 Project Overview & Business Value
Energy grid planners and operators constantly face the challenge of generating electricity to meet fluctuating consumption demands without risking grid overload, wasteful over-generation, or excessive carbon emissions.

This applied AI proof-of-concept is a **Decision-Support Platform** designed to:
1. **Forecast Day-Ahead (t+24) Electricity Demand:** Utilize real-world historical grid load, calendar parameters, and atmospheric weather records to predict exact consumption over the next 24 hours.
2. **Provide Actionable Explainability (XAI):** Go beyond black-box forecasting by presenting explainable AI insights (SHAP analysis) so energy engineers understand *why* certain demand spikes occur (e.g., severe heat, holiday weekends).
3. **Advanced Energy-Mix Optimization (Optional Module):** Leverage Linear Programming (`PuLP`) to recommend an economically optimal and environmentally clean power plant dispatch schedule (wind, solar, hydro, coal, nuclear, biomass) under user-defined renewable share floors and carbon emission caps.

---

## 👥 Team Members & Contribution Breakdown

Our team followed a collaborative applied engineering workflow to build the three foundational pillars of the AI architecture:

| Team Member | Workshop Responsibility & Role | Detailed Contributions | Internal Timeline |
| :--- | :--- | :--- | :--- |
| **Lavinia** | **Part 1: Data Science & Modeling Lead** *(Jupyter Notebooks & ML Pipeline)* | • Business domain exploratory analysis & data cleaning.<br>• Feature engineering (cyclic time math, lags, rolling statistics).<br>• Training baseline & advanced ML models (Scikit-Learn/XGBoost).<br>• SHAP explainability analysis and exporting artifacts (`.joblib`). | Completed by **Tuesday** |
| **Arif** | **Part 2: Backend Engineering Lead** *(FastAPI Prediction Service)* | • Architecting automated REST API server using FastAPI & Uvicorn.<br>• Implementing data validation contracts using Pydantic schemas.<br>• Automating deterministic online preprocessing & inference execution.<br>• Integrating decision-support linear programming optimization module. | Completed by **Wednesday** |
| **Jimmy** | **Part 3: Frontend & UI/UX Lead** *(Modular Streamlit Dashboard)* | • Architecting a multi-page, modular Streamlit user interface.<br>• Connecting frontend widgets to backend API via interactive networking.<br>• Building dynamic visual charting components (Plotly charts & KPI cards).<br>• Ensuring seamless user journey from upload to decision interpretation. | Completed by **Thursday** |

---

## 🏛️ System Architecture
To ensure scalability, maintainability, and clean separation of concerns, our codebase strictly implements a **three-tier architecture**:
