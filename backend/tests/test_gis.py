from app.gis.coordinates import validate_coordinate
from app.gis.geojson import build_stations_feature_collection
from app.gis.spatial_validation import build_gis_summary


def test_valid_coordinate_acceptance():
    res = validate_coordinate(20.89, 86.014)
    assert res["valid"] is True
    assert res["latitude"] == 20.89
    assert res["longitude"] == 86.014


def test_invalid_latitude_rejection():
    res = validate_coordinate(95.0, 86.0)
    assert res["valid"] is False
    assert "Latitude" in res["error"]


def test_invalid_longitude_rejection():
    res = validate_coordinate(20.0, 185.0)
    assert res["valid"] is False
    assert "Longitude" in res["error"]


def test_missing_coordinate_handling():
    res = validate_coordinate(None, 86.0)
    assert res["valid"] is False
    assert "Missing" in res["error"]


def test_geojson_eligibility_default_and_pending_opt_in():
    sample = [
        {
            "station_id": "S_CONF", "station_name": "Jenapur", "river": "Brahmani", "basin": "Brahmani-Baitarni",
            "latitude": 20.89, "longitude": 86.014, "coordinate_valid": True,
            "verification_status": "confirmed", "raw_registry_status": "WATERSHED_ADJACENT_CWC_CONFIRMED",
        },
        {
            "station_id": "S_PROB", "station_name": "Munduli-Naraj", "river": "Mahanadi", "basin": "Mahanadi",
            "latitude": 20.449, "longitude": 86.0, "coordinate_valid": True,
            "verification_status": "probable", "raw_registry_status": "INDOFLOODS_1EVENT_ONLY",
        },
        {
            "station_id": "S_PEND", "station_name": "Basantpur", "river": "Mahanadi", "basin": "Mahanadi",
            "latitude": 20.95, "longitude": 83.65, "coordinate_valid": True,
            "verification_status": "pending", "raw_registry_status": "PENDING_CWC_MANUAL_DOWNLOAD",
        },
        {
            "station_id": "S_EXCL", "station_name": "ExcludedSt", "river": "R", "basin": "B",
            "latitude": 19.0, "longitude": 82.0, "coordinate_valid": True,
            "verification_status": "excluded", "raw_registry_status": "EXCLUDED",
            "exclusion_reason": "Excluded non-Mahanadi",
        },
    ]

    # Default: confirmed + probable only (2 included, 2 excluded)
    fc_def = build_stations_feature_collection(sample, include_pending=False)
    assert fc_def["metadata"]["included_count"] == 2
    assert fc_def["metadata"]["excluded_count"] == 2
    ids_def = [f["id"] for f in fc_def["features"]]
    assert ids_def == ["S_CONF", "S_PROB"]
    assert fc_def["features"][0]["properties"]["eligibility_tier"] == "confirmed"
    assert fc_def["features"][0]["properties"]["is_verified"] is True
    assert fc_def["features"][1]["properties"]["eligibility_tier"] == "probable"
    assert fc_def["features"][1]["properties"]["is_verified"] is False

    # Opt-in: confirmed + probable + pending (3 included, 1 excluded; excluded NEVER appears)
    fc_opt = build_stations_feature_collection(sample, include_pending=True)
    assert fc_opt["metadata"]["included_count"] == 3
    assert fc_opt["metadata"]["excluded_count"] == 1
    assert [f["id"] for f in fc_opt["features"]] == ["S_CONF", "S_PROB", "S_PEND"]
    assert fc_opt["features"][2]["properties"]["eligibility_tier"] == "pending_candidate"
    assert fc_opt["features"][2]["properties"]["is_verified"] is False

    summary = build_gis_summary(sample, include_pending=False)
    assert summary["stations_included_in_map"] == 2
    assert summary["stations_excluded_from_map"] == 2
