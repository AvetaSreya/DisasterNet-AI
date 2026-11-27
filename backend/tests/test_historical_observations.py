from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_observation_summary_confirmed_station():
    resp = client.get("/api/v1/gis/stations/WS_AKHU_IF694/observation-summary")
    assert resp.status_code == 200
    data = resp.json()
    assert data["available"] is True
    assert data["status"] == "available"
    assert data["total_records"] == 78
    assert data["thresholds_m"]["warning_level_m"] == 17.83
    assert "not a real-time feed" in data["data_qualification"].lower()


def test_historical_observations_bounded_and_date_filtered():
    resp = client.get("/api/v1/gis/stations/WS_JENA_IF759/historical-observations?limit=10")
    assert resp.status_code == 200
    data = resp.json()
    assert data["available"] is True
    assert data["returned_records"] == 10
    assert len(data["observations"]) == 10

    filtered = client.get(
        "/api/v1/gis/stations/WS_JENA_IF759/historical-observations"
        "?start_date=2024-01-01&end_date=2024-12-31&limit=50"
    )
    assert filtered.status_code == 200
    fdata = filtered.json()
    assert fdata["returned_records"] <= 50
    for row in fdata["observations"]:
        assert "2024-01-01" <= row["date"] <= "2024-12-31"


def test_historical_observations_limit_enforced():
    resp = client.get("/api/v1/gis/stations/WS_AKHU_IF694/historical-observations?limit=201")
    assert resp.status_code == 422


def test_observation_unavailable_for_station_without_series():
    probable_resp = client.get("/api/v1/gis/stations/MH_MUND_MH03/observation-summary")
    assert probable_resp.status_code == 200
    assert probable_resp.json()["available"] is False
    assert probable_resp.json()["status"] == "unavailable"

    pending_resp = client.get("/api/v1/gis/stations/MH_BASA_MH01/historical-observations")
    assert pending_resp.status_code == 200
    assert pending_resp.json()["available"] is False
    assert pending_resp.json()["observations"] == []


def test_excluded_and_unknown_stations_rejected():
    excl_sum = client.get("/api/v1/gis/stations/EXCL_JENA_BB003/observation-summary")
    assert excl_sum.status_code == 404

    excl_obs = client.get("/api/v1/gis/stations/EXCL_JENA_BB003/historical-observations")
    assert excl_obs.status_code == 404

    unknown = client.get("/api/v1/gis/stations/NONEXISTENT_ID/observation-summary")
    assert unknown.status_code == 404
