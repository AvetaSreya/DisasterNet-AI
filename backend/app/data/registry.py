from typing import Any, Dict, List, Optional
from app.data.catalog import DatasetCatalog
from app.data.loaders import load_csv_rows
from app.data.validators import validate_dataset_rows
from app.gis.coordinates import validate_coordinate

STATUS_MAP = {
    "WATERSHED_ADJACENT_CWC_CONFIRMED": "confirmed",
    "INDOFLOODS_1EVENT_ONLY": "probable",
    "PENDING_CWC_MANUAL_DOWNLOAD": "pending",
    "EXCLUDED": "excluded",
}


def _parse_float(val: Any) -> Optional[float]:
    if val is None:
        return None
    s = str(val).strip()
    if s == "":
        return None
    try:
        return float(s)
    except ValueError:
        return None


class StationRegistryService:
    def __init__(self, catalog: Optional[DatasetCatalog] = None, dataset_id: str = "station_registry"):
        self._catalog = catalog if catalog is not None else DatasetCatalog()
        self._dataset_id = dataset_id

    def load_all(self) -> Dict[str, Any]:
        loaded = load_csv_rows(self._catalog, self._dataset_id)
        validation = validate_dataset_rows(
            rows=loaded["rows"],
            columns=loaded["columns"],
            required_columns=(
                "internal_station_id",
                "station_name",
                "river_name",
                "basin_name",
                "latitude",
                "longitude",
                "registry_status",
            ),
            id_column="internal_station_id",
            date_columns=("cwc_start_date", "cwc_end_date"),
            numeric_columns=("latitude", "longitude"),
        )
        stations: List[Dict[str, Any]] = []
        for row in loaded["rows"]:
            raw_status = (row.get("registry_status") or "").strip()
            norm_status = STATUS_MAP.get(raw_status, "pending")
            lat_val = _parse_float(row.get("latitude"))
            lon_val = _parse_float(row.get("longitude"))
            coord_check = validate_coordinate(row.get("latitude"), row.get("longitude"))
            stations.append({
                "station_id": (row.get("internal_station_id") or "").strip(),
                "indofloods_gauge_id": (row.get("indofloods_gauge_id") or "").strip(),
                "cwc_station_id": (row.get("cwc_station_id") or "").strip(),
                "station_name": (row.get("station_name") or "").strip(),
                "river": (row.get("river_name") or "").strip(),
                "basin": (row.get("basin_name") or "").strip(),
                "latitude": lat_val,
                "longitude": lon_val,
                "coordinate_valid": coord_check["valid"],
                "coordinate_error": coord_check["error"],
                "verification_status": norm_status,
                "raw_registry_status": raw_status,
                "geographic_verification_status": (row.get("geographic_verification_status") or "").strip(),
                "temporal_verification_status": (row.get("temporal_verification_status") or "").strip(),
                "exclusion_reason": (row.get("exclusion_reason") or "").strip(),
            })
        return {"stations": stations, "validation": validation.to_dict()}

    def list_stations(
        self,
        basin: Optional[str] = None,
        river: Optional[str] = None,
        status: Optional[str] = None,
        search: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        stations = self.load_all()["stations"]
        if basin:
            b_low = basin.strip().lower()
            stations = [s for s in stations if b_low in s["basin"].lower()]
        if river:
            r_low = river.strip().lower()
            stations = [s for s in stations if r_low in s["river"].lower()]
        if status:
            st_low = status.strip().lower()
            stations = [
                s for s in stations
                if s["verification_status"].lower() == st_low or s["raw_registry_status"].lower() == st_low
            ]
        if search:
            q_low = search.strip().lower()
            stations = [
                s for s in stations
                if q_low in s["station_name"].lower() or q_low in s["station_id"].lower()
            ]
        return stations

    def get_station(self, station_id: str) -> Dict[str, Any]:
        sid = station_id.strip()
        for s in self.load_all()["stations"]:
            if s["station_id"] == sid:
                return s
        raise KeyError(f"Station '{station_id}' not found.")
