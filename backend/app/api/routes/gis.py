from fastapi import APIRouter, HTTPException, Query
from app.data.loaders import DatasetLoadError
from app.data.registry import StationRegistryService
from app.gis.geojson import build_stations_feature_collection
from app.gis.spatial_validation import build_gis_summary

router = APIRouter(prefix="/gis", tags=["gis"])
_registry = StationRegistryService()


@router.get("/stations")
def get_gis_stations(include_pending: bool = Query(default=False)):
    try:
        stations = _registry.load_all()["stations"]
        return build_stations_feature_collection(stations, include_pending=include_pending)
    except DatasetLoadError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.get("/stations/summary")
def get_gis_stations_summary(include_pending: bool = Query(default=False)):
    try:
        stations = _registry.load_all()["stations"]
        return build_gis_summary(stations, include_pending=include_pending)
    except DatasetLoadError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
