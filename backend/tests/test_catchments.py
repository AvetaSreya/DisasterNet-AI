import json
from pathlib import Path
from fastapi.testclient import TestClient
import pytest

from app.data.catalog import DatasetCatalog, DatasetEntry
from app.data.loaders import DatasetLoadError
from app.gis.catchments import CatchmentService
from app.main import app

client = TestClient(app)


def test_gis_catchments_returns_eligible_geojson():
    resp = client.get("/api/v1/gis/catchments")
    assert resp.status_code == 200
    data = resp.json()
    assert data["type"] == "FeatureCollection"
    assert data["metadata"]["total_catchments"] == 3
    assert data["metadata"]["confirmed_count"] == 2
    assert data["metadata"]["probable_count"] == 1

    features = data["features"]
    assert len(features) == 3
    ids = {f["properties"]["catchment_id"] for f in features}
    assert ids == {"INDOFLOODS-gauge-694", "INDOFLOODS-gauge-759", "INDOFLOODS-gauge-734"}

    for feat in features:
        assert feat["geometry"]["type"] in ("Polygon", "MultiPolygon")
        assert feat["properties"]["eligibility_status"] in ("confirmed", "probable")
        assert feat["properties"]["geometry_valid"] is True


def test_gis_catchments_summary():
    resp = client.get("/api/v1/gis/catchments/summary")
    assert resp.status_code == 200
    data = resp.json()
    assert data["total_catchments"] == 3
    assert data["by_eligibility_status"] == {"confirmed": 2, "probable": 1}
    assert len(data["catchments"]) == 3


def test_gis_catchment_detail_found_and_not_found():
    ok = client.get("/api/v1/gis/catchments/INDOFLOODS-gauge-694")
    assert ok.status_code == 200
    feat = ok.json()
    assert feat["type"] == "Feature"
    assert feat["properties"]["station_id"] == "WS_AKHU_IF694"

    missing = client.get("/api/v1/gis/catchments/INDOFLOODS-gauge-99999")
    assert missing.status_code == 404


def test_catchment_service_rejects_out_of_bounds_geometry(tmp_path: Path):
    bad_geojson = {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [[[200.0, 10.0], [201.0, 10.0], [201.0, 11.0], [200.0, 10.0]]],
                },
                "properties": {
                    "catchment_id": "BAD-1",
                    "station_id": "WS_TEST",
                    "eligibility_status": "confirmed",
                },
            }
        ],
    }
    gj_path = tmp_path / "bad.geojson"
    gj_path.write_text(json.dumps(bad_geojson), encoding="utf-8")
    catalog = DatasetCatalog(
        registry={
            "eligible_catchments": DatasetEntry(
                dataset_id="eligible_catchments",
                name="Bad",
                relative_path="bad.geojson",
                file_format="GeoJSON",
                category="application",
                source="test",
                milestone="test",
                approved_for_app=True,
                read_write_policy="READ_ONLY",
            )
        },
        root=tmp_path,
    )
    svc = CatchmentService(catalog=catalog)
    with pytest.raises(DatasetLoadError):
        svc.list_catchments()
