from typing import Optional
from fastapi import APIRouter, HTTPException, Query
from app.data.loaders import DatasetLoadError
from app.data.registry import StationRegistryService

router = APIRouter(prefix="/stations", tags=["stations"])
_registry = StationRegistryService()


@router.get("")
def list_stations(
    basin: Optional[str] = Query(default=None),
    river: Optional[str] = Query(default=None),
    status: Optional[str] = Query(default=None),
    search: Optional[str] = Query(default=None),
):
    try:
        data = _registry.load_all()
        filtered = _registry.list_stations(basin=basin, river=river, status=status, search=search)
        return {
            "total_stations": len(filtered),
            "validation": data["validation"],
            "stations": filtered,
        }
    except DatasetLoadError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.get("/{station_id}")
def get_station(station_id: str):
    try:
        return _registry.get_station(station_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=f"Station '{station_id}' not found.") from exc
    except DatasetLoadError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
