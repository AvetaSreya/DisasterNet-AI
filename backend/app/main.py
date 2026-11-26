from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.routes.health import router as health_router
from app.api.routes.datasets import router as datasets_router
from app.api.routes.stations import router as stations_router
from app.api.routes.gis import router as gis_router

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
app.include_router(datasets_router, prefix=settings.api_prefix)
app.include_router(stations_router, prefix=settings.api_prefix)
app.include_router(gis_router, prefix=settings.api_prefix)
