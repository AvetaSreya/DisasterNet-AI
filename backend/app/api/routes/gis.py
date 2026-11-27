from typing import Optional
from fastapi import APIRouter, HTTPException, Query
from app.data.loaders import DatasetLoadError
from app.data.observations import (
    DEFAULT_OBSERVATION_LIMIT,
    MAX_OBSERVATION_LIMIT,
    HistoricalObservationService,
    StationUnavailableError,
)
from app.data.registry import StationRegistryService
from app.gis.catchments import CatchmentService
from app.gis.geojson import build_stations_feature_collection
from app.gis.spatial_validation import build_gis_summary

router = APIRouter(prefix="/gis", tags=["gis"])
_registry = StationRegistryService()
_catchments = CatchmentService()
_observations = HistoricalObservationService()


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


@router.get("/catchments")
def get_gis_catchments():
    try:
        return _catchments.list_catchments()
    except DatasetLoadError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.get("/catchments/summary")
def get_gis_catchments_summary():
    try:
        return _catchments.get_summary()
    except DatasetLoadError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.get("/catchments/{catchment_id}")
def get_gis_catchment_detail(catchment_id: str):
    try:
        feature = _catchments.get_catchment(catchment_id)
    except DatasetLoadError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    if feature is None:
        raise HTTPException(status_code=404, detail=f"Catchment '{catchment_id}' not found or not eligible.")
    return feature


@router.get("/stations/{station_id}/historical-observations")
def get_station_historical_observations(
    station_id: str,
    start_date: Optional[str] = Query(default=None),
    end_date: Optional[str] = Query(default=None),
    limit: int = Query(default=DEFAULT_OBSERVATION_LIMIT, ge=1, le=MAX_OBSERVATION_LIMIT),
):
    try:
        return _observations.get_historical_observations(
            station_id=station_id,
            start_date=start_date,
            end_date=end_date,
            limit=limit,
        )
    except StationUnavailableError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except DatasetLoadError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.get("/stations/{station_id}/observation-summary")
def get_station_observation_summary(station_id: str):
    try:
        return _observations.get_observation_summary(station_id=station_id)
    except StationUnavailableError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except DatasetLoadError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
