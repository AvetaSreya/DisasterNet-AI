from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List, Optional

# Project root: DisasterNet/ (backend/app/data/catalog.py -> parents[3])
PROJECT_ROOT = Path(__file__).resolve().parents[3]


@dataclass(frozen=True)
class DatasetEntry:
    dataset_id: str
    name: str
    relative_path: str
    file_format: str
    category: str  # raw | processed | metadata
    source: str
    milestone: str
    approved_for_app: bool
    read_write_policy: str
    date_range: Optional[str] = None
    record_summary: Optional[str] = None
    required_columns: tuple[str, ...] = ()

    def to_public_dict(self) -> Dict:
        full_path = PROJECT_ROOT / self.relative_path
        exists = full_path.exists()
        size_bytes = 0
        if exists:
            if full_path.is_file():
                size_bytes = full_path.stat().st_size
            elif full_path.is_dir():
                size_bytes = sum(f.stat().st_size for f in full_path.rglob("*") if f.is_file())
        d = asdict(self)
        d.pop("required_columns", None)
        d["available_locally"] = exists
        d["size_bytes"] = size_bytes
        return d


REGISTERED_DATASETS: Dict[str, DatasetEntry] = {
    "station_registry": DatasetEntry(
        dataset_id="station_registry",
        name="Monitoring Station Registry",
        relative_path="data/interim/station_registry.csv",
        file_format="CSV",
        category="metadata",
        source="CWC / INDOFLOODS / Milestone 2B-2C Audit",
        milestone="Milestone 2B-2C",
        approved_for_app=True,
        read_write_policy="READ_ONLY",
        date_range="2014-06-16 to 2020-12-31 (station metadata)",
        record_summary="19 stations, 24 columns",
        required_columns=(
            "internal_station_id",
            "station_name",
            "river_name",
            "basin_name",
            "latitude",
            "longitude",
            "registry_status",
        ),
    ),
    "daily_max_water_level": DatasetEntry(
        dataset_id="daily_max_water_level",
        name="QC Daily Max Water Level",
        relative_path="data/processed/milestone_2d_1_daily_max_water_level.csv",
        file_format="CSV",
        category="processed",
        source="CWC Telemetry + INDOFLOODS Thresholds",
        milestone="Milestone 2D.1",
        approved_for_app=True,
        read_write_policy="READ_ONLY",
        date_range="2014-06-16 to 2025-12-29",
        record_summary="3,669 daily records across 6 included stations",
        required_columns=("date", "station_label", "daily_max_wl_m", "warning_level_m", "policy_pass_12obs"),
    ),
    "regression_pairs": DatasetEntry(
        dataset_id="regression_pairs",
        name="Finalized Next-Day Regression Pairs",
        relative_path="data/processed/milestone_2d_1_regression_pairs.csv",
        file_format="CSV",
        category="processed",
        source="CWC Telemetry + INDOFLOODS Thresholds",
        milestone="Milestone 2D.1",
        approved_for_app=True,
        read_write_policy="READ_ONLY",
        date_range="2014-06-16 to 2025-05-23",
        record_summary="2,991 consecutive-day pairs (2,857 primary, 134 limited)",
        required_columns=("station_label", "date_D", "date_D1", "D_max_wl", "target_D1_max_wl", "warning_level_m"),
    ),
    "daily_catchment_rainfall": DatasetEntry(
        dataset_id="daily_catchment_rainfall",
        name="Catchment-Area-Weighted Daily Rainfall",
        relative_path="data/processed/milestone_2g_daily_catchment_rainfall.csv",
        file_format="CSV",
        category="processed",
        source="IMD 0.25-deg Gridded Rainfall + INDOFLOODS Catchments (EPSG:6933)",
        milestone="Milestone 2G",
        approved_for_app=True,
        read_write_policy="READ_ONLY",
        date_range="2014, 2019-2025",
        record_summary="17,532 station-days across 6 catchments",
        required_columns=("station_label", "date", "catchment_rain_mm", "valid_area_pct"),
    ),
    "rainfall_features": DatasetEntry(
        dataset_id="rainfall_features",
        name="Conservative Antecedent Rainfall Features (D-1 Cutoff)",
        relative_path="data/processed/milestone_2g_rainfall_features.csv",
        file_format="CSV",
        category="processed",
        source="IMD 0.25-deg Gridded Rainfall",
        milestone="Milestone 2G",
        approved_for_app=True,
        read_write_policy="READ_ONLY",
        date_range="2014-06-16 to 2025-05-23",
        record_summary="2,991 feature rows, 20 columns",
        required_columns=("station_label", "date_D", "rainfall_lag_1", "rainfall_sum_7d", "rainfall_7d_complete"),
    ),
    "regression_pairs_with_rainfall": DatasetEntry(
        dataset_id="regression_pairs_with_rainfall",
        name="Experimental Regression Pairs with Catchment Rainfall",
        relative_path="data/processed/milestone_2g_regression_pairs_with_rainfall.csv",
        file_format="CSV",
        category="processed",
        source="CWC + IMD + INDOFLOODS",
        milestone="Milestone 2G",
        approved_for_app=True,
        read_write_policy="READ_ONLY",
        date_range="2014-06-16 to 2025-05-23",
        record_summary="2,991 pairs, 40 columns",
        required_columns=("station_label", "date_D", "target_D1_max_wl", "rainfall_lag_1", "rainfall_sum_7d"),
    ),
    "indofloods_metadata": DatasetEntry(
        dataset_id="indofloods_metadata",
        name="INDOFLOODS Gauge Metadata",
        relative_path="data/raw/indofloods/metadata_indofloods.csv",
        file_format="CSV",
        category="raw",
        source="INDOFLOODS (Zenodo)",
        milestone="Milestone 2A",
        approved_for_app=False,
        read_write_policy="READ_ONLY_ARCHIVE",
        date_range="1965-2020",
        record_summary="214 gauges, 18 columns",
        required_columns=("GaugeID", "Station", "Latitude", "Longitude", "Warning Level", "Danger Level"),
    ),
    "indofloods_events": DatasetEntry(
        dataset_id="indofloods_events",
        name="INDOFLOODS Flood Events",
        relative_path="data/raw/indofloods/floodevents_indofloods.csv",
        file_format="CSV",
        category="raw",
        source="INDOFLOODS (Zenodo)",
        milestone="Milestone 2A",
        approved_for_app=False,
        read_write_policy="READ_ONLY_ARCHIVE",
        date_range="1965-2020",
        record_summary="4,548 flood events across 155 gauges",
        required_columns=("EventID", "Start Date", "End Date"),
    ),
    "cwc_stations_enumerated": DatasetEntry(
        dataset_id="cwc_stations_enumerated",
        name="CWC NWDP Enumerated Stations",
        relative_path="data/raw/cwc/cwc_all_enumerated_stations.csv",
        file_format="CSV",
        category="raw",
        source="CWC NWDP CKAN",
        milestone="Milestone 2C",
        approved_for_app=False,
        read_write_policy="READ_ONLY_ARCHIVE",
        record_summary="Enumerated CWC telemetry stations",
    ),
    "imd_rainfall_archive": DatasetEntry(
        dataset_id="imd_rainfall_archive",
        name="IMD 0.25-deg Daily Gridded Rainfall (.grd)",
        relative_path="data/raw/imd/rain",
        file_format="GRD (IEEE-754 float32)",
        category="raw",
        source="IMD Pune (imdpune.gov.in)",
        milestone="Milestone 2F",
        approved_for_app=False,
        read_write_policy="READ_ONLY_ARCHIVE",
        date_range="2014, 2019, 2021-2025 (2020 in legacy archive)",
        record_summary="7 annual .grd files in active workspace",
    ),
    "eligible_catchments": DatasetEntry(
        dataset_id="eligible_catchments",
        name="Eligible Station Catchment Boundaries (INDOFLOODS)",
        relative_path="data/application/eligible_catchments.geojson",
        file_format="GeoJSON",
        category="application",
        source="INDOFLOODS Catchments + Station Registry",
        milestone="Milestone 3D.1",
        approved_for_app=True,
        read_write_policy="READ_ONLY",
        record_summary="3 catchment polygons for eligible stations (2 confirmed, 1 probable)",
    ),
}


class DatasetCatalog:
    def __init__(self, registry: Optional[Dict[str, DatasetEntry]] = None, root: Optional[Path] = None):
        self._registry = registry if registry is not None else REGISTERED_DATASETS
        self._root = root if root is not None else PROJECT_ROOT

    def list_datasets(self) -> List[Dict]:
        items = []
        for entry in self._registry.values():
            d = self._entry_to_dict(entry)
            items.append(d)
        return items

    def get_entry(self, dataset_id: str) -> DatasetEntry:
        if dataset_id not in self._registry:
            raise KeyError(f"Unknown dataset_id: {dataset_id}")
        return self._registry[dataset_id]

    def get_metadata(self, dataset_id: str) -> Dict:
        return self._entry_to_dict(self.get_entry(dataset_id))

    def resolve_path(self, dataset_id: str) -> Path:
        entry = self.get_entry(dataset_id)
        return self._root / entry.relative_path

    def exists(self, dataset_id: str) -> bool:
        return self.resolve_path(dataset_id).exists()

    def _entry_to_dict(self, entry: DatasetEntry) -> Dict:
        full_path = self._root / entry.relative_path
        exists = full_path.exists()
        size_bytes = 0
        if exists:
            if full_path.is_file():
                size_bytes = full_path.stat().st_size
            elif full_path.is_dir():
                size_bytes = sum(f.stat().st_size for f in full_path.rglob("*") if f.is_file())
        return {
            "dataset_id": entry.dataset_id,
            "name": entry.name,
            "relative_path": entry.relative_path,
            "file_format": entry.file_format,
            "category": entry.category,
            "source": entry.source,
            "milestone": entry.milestone,
            "approved_for_app": entry.approved_for_app,
            "read_write_policy": entry.read_write_policy,
            "date_range": entry.date_range,
            "record_summary": entry.record_summary,
            "available_locally": exists,
            "size_bytes": size_bytes,
        }
