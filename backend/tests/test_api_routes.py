from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_datasets_endpoints():
    r = client.get("/api/v1/datasets")
    assert r.status_code == 200
    data = r.json()
    assert data["total_datasets"] >= 6

    r_one = client.get("/api/v1/datasets/station_registry")
    assert r_one.status_code == 200
    assert r_one.json()["dataset_id"] == "station_registry"

    r_stat = client.get("/api/v1/datasets/station_registry/status")
    assert r_stat.status_code == 200
    assert r_stat.json()["fully_validated"] is True
    assert r_stat.json()["validation"]["valid"] is True

    r_404 = client.get("/api/v1/datasets/unknown_ds_xyz")
    assert r_404.status_code == 404


def test_stations_endpoints():
    r = client.get("/api/v1/stations")
    assert r.status_code == 200
    assert r.json()["total_stations"] == 19

    r_filt = client.get("/api/v1/stations?basin=Mahanadi")
    assert r_filt.status_code == 200
    assert r_filt.json()["total_stations"] == 7

    r_one = client.get("/api/v1/stations/MH_MUND_MH03")
    assert r_one.status_code == 200
    assert r_one.json()["station_name"] == "Munduli-Naraj"

    r_404 = client.get("/api/v1/stations/DOES_NOT_EXIST")
    assert r_404.status_code == 404


def test_gis_endpoints_default_and_pending_opt_in():
    # Default excludes pending (6) and excluded (10) -> 3 included
    r_geo = client.get("/api/v1/gis/stations")
    assert r_geo.status_code == 200
    geo = r_geo.json()
    assert geo["type"] == "FeatureCollection"
    assert geo["metadata"]["include_pending"] is False
    assert geo["metadata"]["included_count"] == 3
    assert geo["metadata"]["excluded_count"] == 16
    assert [f["id"] for f in geo["features"]] == ["WS_AKHU_IF694", "WS_JENA_IF759", "MH_MUND_MH03"]

    # Opt-in includes pending (6) -> 9 included, 10 excluded
    r_geo_p = client.get("/api/v1/gis/stations?include_pending=true")
    assert r_geo_p.status_code == 200
    geo_p = r_geo_p.json()
    assert geo_p["metadata"]["include_pending"] is True
    assert geo_p["metadata"]["included_count"] == 9
    assert geo_p["metadata"]["excluded_count"] == 10

    r_sum = client.get("/api/v1/gis/stations/summary")
    assert r_sum.status_code == 200
    s = r_sum.json()
    assert s["total_registered_stations"] == 19
    assert s["stations_with_valid_coordinates"] == 19
    assert s["stations_included_in_map"] == 3
    assert s["stations_excluded_from_map"] == 16
