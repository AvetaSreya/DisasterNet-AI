# Milestone 3A — Backend Setup

- **Virtual Environment:** `backend/.venv/` (`Python 3.11.9`).
- **Pinned Dependencies (`backend/requirements.txt`):** `fastapi==0.115.6`, `uvicorn[standard]==0.34.0`, `pydantic==2.10.4`, `python-dotenv==1.0.1`, `pytest==8.3.4`, `httpx==0.28.1`.
- **Configuration (`backend/app/core/config.py`):** Loads `APP_NAME`, `APP_VERSION`, `APP_ENV`, `API_PREFIX`, `BACKEND_HOST`, `BACKEND_PORT`, and `CORS_ORIGINS` from environment variables (safe defaults in `backend/.env.example`).
- **Application (`backend/app/main.py` & `backend/app/api/routes/health.py`):** Initializes FastAPI (`DisasterNet AI`, development version `1.0.0`), configures local development CORS (`localhost:5173`, `127.0.0.1:5173`), and exposes `GET /api/v1/health`.
