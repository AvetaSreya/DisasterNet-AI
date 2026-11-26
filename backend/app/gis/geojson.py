from typing import Any, Dict, List, Sequence
from app.gis.coordinates import validate_coordinate


def build_stations_feature_collection(
    stations: Sequence[Dict[str, Any]],
    include_pending: bool = False,
) -> Dict[str, Any]:
    """
    Build RFC 7946 GeoJSON FeatureCollection (WGS84 / EPSG:4326, [longitude, latitude]).
    Eligibility rules:
      - 'confirmed': included by default
      - 'probable': included by default, visibly tagged as 'probable'
      - 'pending': excluded by default; included only when include_pending=True
      - 'excluded' or invalid/missing coordinates: NEVER included
    """
    features: List[Dict[str, Any]] = []
    excluded_records: List[Dict[str, Any]] = []

    for st in stations:
        coord = validate_coordinate(st.get("latitude"), st.get("longitude"))
        status = st.get("verification_status", "pending")

        if not coord["valid"]:
            excluded_records.append({
                "station_id": st.get("station_id"),
                "station_name": st.get("station_name"),
                "verification_status": status,
                "reason": coord["error"],
            })
            continue

        if status == "excluded":
            excluded_records.append({
                "station_id": st.get("station_id"),
                "station_name": st.get("station_name"),
                "verification_status": status,
                "reason": st.get("exclusion_reason") or "Excluded by station registry status.",
            })
            continue

        if status == "pending" and not include_pending:
            excluded_records.append({
                "station_id": st.get("station_id"),
                "station_name": st.get("station_name"),
                "verification_status": status,
                "reason": "Pending verification; excluded by default (pass include_pending=true to view candidates).",
            })
            continue

        eligibility_tier = (
            "confirmed"
            if status == "confirmed"
            else "probable"
            if status == "probable"
            else "pending_candidate"
        )

        features.append({
            "type": "Feature",
            "id": st["station_id"],
            "geometry": {
                "type": "Point",
                "coordinates": [coord["longitude"], coord["latitude"]],
            },
            "properties": {
                "station_id": st["station_id"],
                "station_name": st["station_name"],
                "river": st["river"],
                "basin": st["basin"],
                "verification_status": status,
                "eligibility_tier": eligibility_tier,
                "is_verified": status == "confirmed",
                "raw_registry_status": st.get("raw_registry_status", ""),
                "latitude": coord["latitude"],
                "longitude": coord["longitude"],
            },
        })

    return {
        "type": "FeatureCollection",
        "metadata": {
            "crs": "EPSG:4326",
            "include_pending": include_pending,
            "included_count": len(features),
            "excluded_count": len(excluded_records),
            "excluded_stations": excluded_records,
        },
        "features": features,
    }
