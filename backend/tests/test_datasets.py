from pathlib import Path
import pytest
from app.data.catalog import DatasetCatalog, DatasetEntry
from app.data.loaders import DatasetLoadError, load_csv_rows
from app.data.validators import validate_dataset_rows


def test_valid_dataset_registration():
    catalog = DatasetCatalog()
    items = catalog.list_datasets()
    ids = {d["dataset_id"] for d in items}
    assert "station_registry" in ids
    assert "regression_pairs_with_rainfall" in ids
    meta = catalog.get_metadata("station_registry")
    assert meta["available_locally"] is True
    assert meta["read_write_policy"] == "READ_ONLY"


def test_unknown_dataset_handling():
    catalog = DatasetCatalog()
    with pytest.raises(KeyError):
        catalog.get_metadata("nonexistent_dataset")


def test_missing_file_handling(tmp_path: Path):
    entry = DatasetEntry(
        dataset_id="missing_ds",
        name="Missing",
        relative_path="does_not_exist.csv",
        file_format="CSV",
        category="metadata",
        source="Test",
        milestone="3B",
        approved_for_app=True,
        read_write_policy="READ_ONLY",
    )
    catalog = DatasetCatalog(registry={"missing_ds": entry}, root=tmp_path)
    with pytest.raises(DatasetLoadError, match="not found"):
        load_csv_rows(catalog, "missing_ds")


def test_valid_csv_loading(tmp_path: Path):
    p = tmp_path / "good.csv"
    p.write_text("id,name\n1,Anandpur\n2,Jenapur\n", encoding="utf-8")
    entry = DatasetEntry(
        dataset_id="good", name="Good", relative_path="good.csv", file_format="CSV",
        category="metadata", source="Test", milestone="3B", approved_for_app=True,
        read_write_policy="READ_ONLY", required_columns=("id", "name"),
    )
    catalog = DatasetCatalog(registry={"good": entry}, root=tmp_path)
    res = load_csv_rows(catalog, "good")
    assert res["total_rows"] == 2
    assert res["rows"][0]["name"] == "Anandpur"


def test_malformed_csv_handling(tmp_path: Path):
    p = tmp_path / "bad.csv"
    p.write_text("id,name\n1,Anandpur,EXTRA_COL\n", encoding="utf-8")
    entry = DatasetEntry(
        dataset_id="bad", name="Bad", relative_path="bad.csv", file_format="CSV",
        category="metadata", source="Test", milestone="3B", approved_for_app=True,
        read_write_policy="READ_ONLY",
    )
    catalog = DatasetCatalog(registry={"bad": entry}, root=tmp_path)
    with pytest.raises(DatasetLoadError, match="Malformed CSV"):
        load_csv_rows(catalog, "bad")


def test_required_column_validation(tmp_path: Path):
    p = tmp_path / "missing_col.csv"
    p.write_text("id,other\n1,abc\n", encoding="utf-8")
    entry = DatasetEntry(
        dataset_id="mc", name="MC", relative_path="missing_col.csv", file_format="CSV",
        category="metadata", source="Test", milestone="3B", approved_for_app=True,
        read_write_policy="READ_ONLY", required_columns=("id", "station_name"),
    )
    catalog = DatasetCatalog(registry={"mc": entry}, root=tmp_path)
    with pytest.raises(DatasetLoadError, match="missing required columns"):
        load_csv_rows(catalog, "mc")


def test_empty_dataset_handling(tmp_path: Path):
    p = tmp_path / "empty.csv"
    p.write_text("id,name\n", encoding="utf-8")
    entry = DatasetEntry(
        dataset_id="empty", name="Empty", relative_path="empty.csv", file_format="CSV",
        category="metadata", source="Test", milestone="3B", approved_for_app=True,
        read_write_policy="READ_ONLY", required_columns=("id", "name"),
    )
    catalog = DatasetCatalog(registry={"empty": entry}, root=tmp_path)
    loaded = load_csv_rows(catalog, "empty")
    report = validate_dataset_rows(loaded["rows"], loaded["columns"], required_columns=("id", "name"))
    assert report.valid is False
    assert any("zero data rows" in e for e in report.errors)
