import math
from typing import Any, Dict, List, Sequence, Tuple


def validate_coordinate(lat: Any, lon: Any) -> Dict[str, Any]:
    """Validate WGS84 (EPSG:4326) latitude [-90, 90] and longitude [-180, 180]."""
    if lat is None or lon is None or str(lat).strip() == "" or str(lon).strip() == "":
        return {"valid": False, "latitude": None, "longitude": None, "error": "Missing latitude or longitude."}

    try:
        lat_f = float(lat)
        lon_f = float(lon)
    except (TypeError, ValueError):
        return {"valid": False, "latitude": None, "longitude": None, "error": "Non-numeric coordinate value."}

    if math.isnan(lat_f) or math.isnan(lon_f) or math.isinf(lat_f) or math.isinf(lon_f):
        return {"valid": False, "latitude": None, "longitude": None, "error": "NaN or infinite coordinate value."}

    if not (-90.0 <= lat_f <= 90.0):
        return {"valid": False, "latitude": lat_f, "longitude": lon_f, "error": f"Latitude {lat_f} out of range [-90, 90]."}

    if not (-180.0 <= lon_f <= 180.0):
        return {"valid": False, "latitude": lat_f, "longitude": lon_f, "error": f"Longitude {lon_f} out of range [-180, 180]."}

    return {"valid": True, "latitude": lat_f, "longitude": lon_f, "error": None}


def detect_duplicate_coordinates(stations: Sequence[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Detect stations sharing identical (latitude, longitude) pairs as warnings."""
    coord_map: Dict[Tuple[float, float], List[str]] = {}
    for st in stations:
        if st.get("coordinate_valid") and st.get("latitude") is not None and st.get("longitude") is not None:
            key = (round(float(st["latitude"]), 6), round(float(st["longitude"]), 6))
            coord_map.setdefault(key, []).append(st["station_id"])
    warnings = []
    for (lat_v, lon_v), ids in coord_map.items():
        if len(ids) > 1:
            warnings.append({"latitude": lat_v, "longitude": lon_v, "station_ids": ids})
    return warnings
