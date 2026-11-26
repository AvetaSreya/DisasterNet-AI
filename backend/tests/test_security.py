from pathlib import Path
from fastapi.testclient import TestClient
from app.main import app
from app.data.catalog import DatasetCatalog, DatasetEntry
from app.data.loaders import load_csv_rows
from app.api.routes.datasets import MAX_VALIDATION_ROWS, evaluate_dataset_status

client = TestClient(app)


def test_path_traversal_and_arbitrary_path_rejected():
    for bad_id in ["..%2F..%2Fetc%2Fpasswd", "C:/Windows/win.ini", "../../data/raw/cwc/cwc_wl_jenapur_1991_2020.csv", "unknown_id"]:
        r = client.get(f"/api/v1/datasets/{bad_id}")
        assert r.status_code in (400, 404)


def test_raw_research_archive_inaccessible_via_status():
    for raw_id in ("indofloods_events", "indofloods_metadata", "imd_rainfall_archive"):
        r = client.get(f"/api/v1/datasets/{raw_id}/status")
        assert r.status_code == 403


def test_normal_approved_dataset_fully_validated():
    r = client.get("/api/v1/datasets/station_registry/status")
    assert r.status_code == 200
    body = r.json()
    assert "rows" not in body
    assert body["fully_validated"] is True
    assert body["validation"]["status"] == "validated"


def test_oversized_dataset_reports_partial_limit_exceeded(tmp_path: Path):
    p = tmp_path / "oversized.csv"
    lines = ["id,val"] + [f"{i},ok" for i in range(MAX_VALIDATION_ROWS + 50)]
    p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    entry = DatasetEntry(
        dataset_id="oversized", name="Oversized", relative_path="oversized.csv", file_format="CSV",
        category="processed", source="Test", milestone="3B.2", approved_for_app=True,
        read_write_policy="READ_ONLY", required_columns=("id", "val"),
    )
    catalog = DatasetCatalog(registry={"oversized": entry}, root=tmp_path)
    res = evaluate_dataset_status(catalog, "oversized")
    assert res["fully_validated"] is False
    assert res["validation"]["valid"] is False
    assert res["validation"]["status"] == "partial_limit_exceeded"
    assert any("validation limit" in w for w in res["validation"]["warnings"])


def test_bounded_csv_read_limit_and_offset(tmp_path: Path):
    p = tmp_path / "bounded.csv"
    p.write_text("id,val\n1,a\n2,b\n3,c\n4,d\n5,e\n", encoding="utf-8")
    entry = DatasetEntry(
        dataset_id="bounded", name="Bounded", relative_path="bounded.csv", file_format="CSV",
        category="processed", source="Test", milestone="3B.2", approved_for_app=True,
        read_write_policy="READ_ONLY", required_columns=("id", "val"),
    )
    catalog = DatasetCatalog(registry={"bounded": entry}, root=tmp_path)
    res = load_csv_rows(catalog, "bounded", limit=2, offset=1)
    assert res["total_rows"] == 5
    assert res["returned_rows"] == 2
    assert [r["id"] for r in res["rows"]] == ["2", "3"]
