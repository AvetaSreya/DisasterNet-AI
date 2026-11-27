from typing import Any, Dict, List, Optional
from app.data.catalog import DatasetCatalog
from app.data.loaders import load_csv_rows
from app.data.registry import StationRegistryService

MAX_OBSERVATION_LIMIT = 200
DEFAULT_OBSERVATION_LIMIT = 60


class StationUnavailableError(Exception):
    """Raised when a station does not exist or is excluded."""


def _to_float(val: Any) -> Optional[float]:
    if val is None or val == "":
        return None
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


def _to_int(val: Any) -> Optional[int]:
    if val is None or val == "":
        return None
    try:
        return int(float(val))
    except (TypeError, ValueError):
        return None


def _to_bool(val: Any) -> bool:
    return str(val).strip().lower() in ("true", "1", "yes")


class HistoricalObservationService:
    """Read-only bounded access to historical daily water-level observations."""

    def __init__(
        self,
        catalog: Optional[DatasetCatalog] = None,
        registry: Optional[StationRegistryService] = None,
    ):
        self._catalog = catalog or DatasetCatalog()
        self._registry = registry or StationRegistryService(catalog=self._catalog)

    def _get_non_excluded_station(self, station_id: str) -> Dict[str, Any]:
        try:
            station = self._registry.get_station(station_id)
        except KeyError as exc:
            raise StationUnavailableError(f"Station '{station_id}' not found.") from exc
        if station.get("verification_status") == "excluded":
            raise StationUnavailableError(f"Station '{station_id}' not found or excluded.")
        return station

    def _load_station_rows(self, station: Dict[str, Any]) -> List[Dict[str, Any]]:
        loaded = load_csv_rows(self._catalog, "daily_max_water_level")
        station_name = str(station.get("station_name") or "").strip().lower()
        gauge_id = str(station.get("indofloods_gauge_id") or "").strip()
        gauge_num = gauge_id.replace("INDOFLOODS-gauge-", "") if gauge_id.startswith("INDOFLOODS-gauge-") else ""

        matched: List[Dict[str, Any]] = []
        for row in loaded["rows"]:
            row_label = str(row.get("station_label", "")).strip().lower()
            row_gauge = str(row.get("gauge_num", "")).strip()
            if (station_name and row_label == station_name) or (gauge_num and row_gauge == gauge_num):
                matched.append(
                    {
                        "date": row["date"],
                        "daily_max_wl_m": _to_float(row.get("daily_max_wl_m")),
                        "daily_mean_wl_m": _to_float(row.get("daily_mean_wl_m")),
                        "daily_min_wl_m": _to_float(row.get("daily_min_wl_m")),
                        "obs_count": _to_int(row.get("obs_count")),
                        "obs_expected": _to_int(row.get("obs_expected")),
                        "coverage_pct": _to_float(row.get("coverage_pct")),
                        "policy_pass_12obs": _to_bool(row.get("policy_pass_12obs")),
                        "warning_level_m": _to_float(row.get("warning_level_m")),
                        "danger_level_m": _to_float(row.get("danger_level_m")),
                        "above_warning": _to_bool(row.get("above_warning")),
                        "above_danger": _to_bool(row.get("above_danger")),
                    }
                )
        matched.sort(key=lambda r: r["date"])
        return matched

    def get_historical_observations(
        self,
        station_id: str,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        limit: int = DEFAULT_OBSERVATION_LIMIT,
    ) -> Dict[str, Any]:
        if limit < 1 or limit > MAX_OBSERVATION_LIMIT:
            raise ValueError(f"limit must be between 1 and {MAX_OBSERVATION_LIMIT}.")

        station = self._get_non_excluded_station(station_id)
        rows = self._load_station_rows(station)

        if not rows:
            return {
                "station_id": station["station_id"],
                "station_name": station["station_name"],
                "verification_status": station["verification_status"],
                "status": "unavailable",
                "available": False,
                "reason": "No verified historical CWC daily water-level series is associated with this station in the approved dataset.",
                "dataset_id": "daily_max_water_level",
                "total_matching_records": 0,
                "returned_records": 0,
                "observations": [],
            }

        filtered = rows
        if start_date:
            filtered = [r for r in filtered if r["date"] >= start_date]
        if end_date:
            filtered = [r for r in filtered if r["date"] <= end_date]

        # Return the most recent `limit` records within the filtered window (chronological order)
        bounded = filtered[-limit:] if len(filtered) > limit else filtered
        return {
            "station_id": station["station_id"],
            "station_name": station["station_name"],
            "verification_status": station["verification_status"],
            "status": "available",
            "available": True,
            "dataset_id": "daily_max_water_level",
            "total_matching_records": len(filtered),
            "returned_records": len(bounded),
            "limit_applied": limit,
            "observations": bounded,
        }

    def get_observation_summary(self, station_id: str) -> Dict[str, Any]:
        station = self._get_non_excluded_station(station_id)
        rows = self._load_station_rows(station)

        if not rows:
            return {
                "station_id": station["station_id"],
                "station_name": station["station_name"],
                "verification_status": station["verification_status"],
                "status": "unavailable",
                "available": False,
                "reason": "No verified historical CWC daily water-level series is associated with this station in the approved dataset.",
                "dataset_id": "daily_max_water_level",
                "total_records": 0,
            }

        wl_values = [r["daily_max_wl_m"] for r in rows if r["daily_max_wl_m"] is not None]
        warning_levels = [r["warning_level_m"] for r in rows if r["warning_level_m"] is not None]
        danger_levels = [r["danger_level_m"] for r in rows if r["danger_level_m"] is not None]
        above_warning_days = sum(1 for r in rows if r["above_warning"])
        above_danger_days = sum(1 for r in rows if r["above_danger"])
        policy_pass_days = sum(1 for r in rows if r["policy_pass_12obs"])
        latest = rows[-1]

        return {
            "station_id": station["station_id"],
            "station_name": station["station_name"],
            "verification_status": station["verification_status"],
            "status": "available",
            "available": True,
            "dataset_id": "daily_max_water_level",
            "total_records": len(rows),
            "policy_pass_12obs_records": policy_pass_days,
            "date_range": {
                "start": rows[0]["date"],
                "end": rows[-1]["date"],
            },
            "water_level_stats_m": {
                "min": min(wl_values) if wl_values else None,
                "max": max(wl_values) if wl_values else None,
                "mean": round(sum(wl_values) / len(wl_values), 3) if wl_values else None,
            },
            "thresholds_m": {
                "warning_level_m": warning_levels[0] if warning_levels else None,
                "danger_level_m": danger_levels[0] if danger_levels else None,
                "above_warning_days": above_warning_days,
                "above_danger_days": above_danger_days,
                "threshold_scope": "Station-specific INDOFLOODS/CWC reference thresholds (not universal across rivers).",
            },
            "latest_observation": latest,
            "data_qualification": "Historical observed daily max water level only; not a real-time feed or flood forecast.",
        }
