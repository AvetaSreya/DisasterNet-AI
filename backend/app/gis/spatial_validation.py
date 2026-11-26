from collections import Counter
from typing import Any, Dict, Sequence
from app.gis.coordinates import detect_duplicate_coordinates, validate_coordinate
from app.gis.geojson import build_stations_feature_collection


def build_gis_summary(stations: Sequence[Dict[str, Any]], include_pending: bool = False) -> Dict[str, Any]:
    total = len(stations)
    valid_coords = 0
    missing_or_invalid = 0
    status_counts: Counter = Counter()

    for st in stations:
        coord = validate_coordinate(st.get("latitude"), st.get("longitude"))
        if coord["valid"]:
            valid_coords += 1
        else:
            missing_or_invalid += 1
        status_counts[st.get("verification_status", "pending")] += 1

    fc = build_stations_feature_collection(stations, include_pending=include_pending)
    dup_warnings = detect_duplicate_coordinates(stations)

    return {
        "crs": "EPSG:4326",
        "include_pending": include_pending,
        "total_registered_stations": total,
        "stations_with_valid_coordinates": valid_coords,
        "stations_without_valid_coordinates": missing_or_invalid,
        "stations_included_in_map": fc["metadata"]["included_count"],
        "stations_excluded_from_map": fc["metadata"]["excluded_count"],
        "excluded_stations": fc["metadata"]["excluded_stations"],
        "verification_status_counts": dict(status_counts),
        "duplicate_coordinate_warnings": dup_warnings,
    }
