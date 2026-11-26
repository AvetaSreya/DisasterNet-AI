from pathlib import Path
import pytest
from app.data.catalog import DatasetCatalog, DatasetEntry
from app.data.registry import StationRegistryService


def test_station_registry_loading():
    svc = StationRegistryService()
    res = svc.load_all()
    assert res["validation"]["valid"] is True
    assert len(res["stations"]) == 19


def test_station_lookup_by_id():
    svc = StationRegistryService()
    st = svc.get_station("WS_JENA_IF759")
    assert st["station_name"] == "Jenapur"
    assert st["verification_status"] == "confirmed"


def test_unknown_station_handling():
    svc = StationRegistryService()
    with pytest.raises(KeyError):
        svc.get_station("UNKNOWN_STATION_999")


def test_duplicate_id_detection(tmp_path: Path):
    p = tmp_path / "dup_stations.csv"
    p.write_text(
        "internal_station_id,station_name,river_name,basin_name,latitude,longitude,registry_status\n"
        "ST1,Alpha,R1,B1,20.5,85.5,WATERSHED_ADJACENT_CWC_CONFIRMED\n"
        "ST1,Beta,R1,B1,20.6,85.6,WATERSHED_ADJACENT_CWC_CONFIRMED\n",
        encoding="utf-8",
    )
    entry = DatasetEntry(
        dataset_id="dup_reg", name="Dup", relative_path="dup_stations.csv", file_format="CSV",
        category="metadata", source="Test", milestone="3B", approved_for_app=True, read_write_policy="READ_ONLY",
    )
    svc = StationRegistryService(catalog=DatasetCatalog(registry={"dup_reg": entry}, root=tmp_path), dataset_id="dup_reg")
    res = svc.load_all()
    assert res["validation"]["valid"] is False
    assert any("Duplicate IDs" in e for e in res["validation"]["errors"])


def test_verification_status_handling():
    svc = StationRegistryService()
    excluded = svc.list_stations(status="excluded")
    pending = svc.list_stations(status="pending")
    confirmed = svc.list_stations(status="confirmed")
    probable = svc.list_stations(status="probable")
    assert len(excluded) == 10
    assert len(pending) == 6
    assert len(confirmed) == 2
    assert len(probable) == 1
