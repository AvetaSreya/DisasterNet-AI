from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.routes.health import router as health_router

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "DisasterNet AI — An AI-Driven Dynamic Disaster Prediction, Evacuation "
        "Routing, and Emergency Resource Management System (Research & Development Foundation)."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(settings.cors_origins),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix=settings.api_prefix)
