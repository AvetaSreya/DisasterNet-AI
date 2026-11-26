# DisasterNet AI

**DisasterNet AI — An AI-Driven Dynamic Disaster Prediction, Evacuation Routing, and Emergency Resource Management System**

## Project Status

- **Completed Research Phase (Milestones 2A–2J):** Data auditing, CWC/INDOFLOODS verification, IMD $0.25^\circ$ rainfall acquisition (`2014`, `2019`–`2025`), catchment-area-weighted feature engineering (`EPSG:6933`), controlled baseline regression experiments (`Persistence`, `Residual_RF_MAE`, `Residual_Ridge`), and research closure.
  - **Operational Forecasting:** **`NO-GO`** (unverified real-time CWC/IMD latency, scarce `D2` exceedances).
  - **Original Mahanadi Flood-Onset Classification:** **`PRESERVED — CURRENTLY BLOCKED BY DATA AVAILABILITY`** (only 1 confirmed INDOFLOODS Mahanadi gauge/event at Naraj; Mahanadi main-stem CWC gauges require manual India-WRIS acquisition).
- **Application Development Phase (Milestone 3A+):** Clean FastAPI + React/Vite foundation established (`Milestone 3A`). Functional modules (forecasting, GIS, evacuation routing, emergency resources) will be implemented in subsequent Milestone 3 stages.

## Technology Stack

- **Backend:** Python 3.11, FastAPI, Uvicorn, Pydantic, python-dotenv, pytest, httpx
- **Frontend:** React 18, Vite 6, JavaScript, HTML, CSS

## Directory Structure

```text
DisasterNet/
├── backend/          # FastAPI application, tests, requirements.txt, .venv/
├── frontend/         # React + Vite application shell
├── data/
│   ├── raw/          # Preserved raw CWC, INDOFLOODS, IMD files
│   ├── processed/    # Preserved Milestone 2D.1 & 2G datasets
│   └── application/  # Application runtime data (Milestone 3+)
├── reports/          # Milestone 2A–2J & Milestone 3A+ audit reports
├── scripts/          # Preserved research scripts
├── .gitignore
├── .env.example
└── README.md
```

## Local Development Setup

### Backend (FastAPI)

```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

- Health check: `GET http://127.0.0.1:8000/api/v1/health`
- Swagger docs: `http://127.0.0.1:8000/docs`
- Tests: `pytest -v`

### Frontend (React + Vite)

```powershell
cd frontend
npm install
npm run dev
```

- Local URL: `http://127.0.0.1:5173`
