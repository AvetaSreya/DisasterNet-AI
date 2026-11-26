import csv
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence
from app.data.catalog import DatasetCatalog


class DatasetLoadError(Exception):
    """Raised when a registered dataset cannot be safely loaded."""


def load_csv_rows(
    catalog: DatasetCatalog,
    dataset_id: str,
    required_columns: Optional[Sequence[str]] = None,
    limit: Optional[int] = None,
    offset: int = 0,
) -> Dict[str, Any]:
    """Safely load bounded rows from a registered CSV dataset."""
    try:
        entry = catalog.get_entry(dataset_id)
    except KeyError as exc:
        raise DatasetLoadError(str(exc)) from exc

    path = catalog.resolve_path(dataset_id)
    if not path.exists() or not path.is_file():
        raise DatasetLoadError(f"Dataset file not found for '{dataset_id}'.")

    req_cols = list(required_columns) if required_columns is not None else list(entry.required_columns)
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
                raise DatasetLoadError(f"Dataset '{dataset_id}' is empty or missing header row.")
            fieldnames = list(reader.fieldnames)
            missing = [c for c in req_cols if c not in fieldnames]
            if missing:
                raise DatasetLoadError(f"Dataset '{dataset_id}' missing required columns: {missing}")

            rows: List[Dict[str, str]] = []
            total_rows = 0
            for idx, row in enumerate(reader):
                if None in row:
                    raise DatasetLoadError(f"Malformed CSV row {idx + 2} in '{dataset_id}': extra columns detected.")
                if len(row) != len(fieldnames):
                    raise DatasetLoadError(f"Malformed CSV row {idx + 2} in '{dataset_id}': column count mismatch.")
                total_rows += 1
                if idx < offset:
                    continue
                if limit is None or len(rows) < limit:
                    rows.append(row)
    except UnicodeDecodeError as exc:
        raise DatasetLoadError(f"Encoding error reading '{dataset_id}': {exc}") from exc
    except csv.Error as exc:
        raise DatasetLoadError(f"CSV parse error in '{dataset_id}': {exc}") from exc

    return {
        "dataset_id": dataset_id,
        "columns": fieldnames,
        "total_rows": total_rows,
        "returned_rows": len(rows),
        "rows": rows,
    }


def load_json_file(path: Path) -> Any:
    if not path.exists() or not path.is_file():
        raise DatasetLoadError(f"JSON file not found: {path.name}")
    try:
        with path.open("r", encoding="utf-8-sig") as f:
            return json.load(f)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise DatasetLoadError(f"Invalid JSON in {path.name}: {exc}") from exc


def load_geojson_file(path: Path) -> Dict[str, Any]:
    data = load_json_file(path)
    if not isinstance(data, dict) or data.get("type") not in ("FeatureCollection", "Feature"):
        raise DatasetLoadError(f"Invalid GeoJSON structure in {path.name}.")
    return data
