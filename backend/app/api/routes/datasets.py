from fastapi import APIRouter, HTTPException
from app.data.catalog import DatasetCatalog
from app.data.loaders import DatasetLoadError, load_csv_rows
from app.data.validators import validate_dataset_rows

router = APIRouter(prefix="/datasets", tags=["datasets"])
_catalog = DatasetCatalog()

MAX_VALIDATION_ROWS = 5000
MAX_VALIDATION_BYTES = 5 * 1024 * 1024  # 5 MB


def evaluate_dataset_status(catalog: DatasetCatalog, dataset_id: str) -> dict:
    meta = catalog.get_metadata(dataset_id)
    entry = catalog.get_entry(dataset_id)

    if not entry.approved_for_app:
        raise PermissionError(f"Dataset '{dataset_id}' is a restricted raw research archive.")

    if not meta["available_locally"]:
        return {
            "dataset_id": dataset_id,
            "available_locally": False,
            "fully_validated": False,
            "validation": {
                "valid": False,
                "status": "missing",
                "warnings": [],
                "errors": ["Dataset file or directory missing locally."],
                "row_count": 0,
            },
        }

    if entry.file_format != "CSV":
        return {
            "dataset_id": dataset_id,
            "available_locally": True,
            "fully_validated": False,
            "validation": {
                "valid": True,
                "status": "non_csv_skipped",
                "warnings": ["Non-CSV binary/archive directory; schema check skipped."],
                "errors": [],
                "row_count": None,
            },
        }

    if meta["size_bytes"] > MAX_VALIDATION_BYTES:
        return {
            "dataset_id": dataset_id,
            "available_locally": True,
            "fully_validated": False,
            "validation": {
                "valid": False,
                "status": "partial_limit_exceeded",
                "warnings": [
                    f"Dataset size ({meta['size_bytes']} bytes) exceeds {MAX_VALIDATION_BYTES}-byte validation cap; full validation skipped."
                ],
                "errors": [],
                "row_count": None,
            },
        }

    loaded = load_csv_rows(catalog, dataset_id, limit=MAX_VALIDATION_ROWS + 1)
    if len(loaded["rows"]) > MAX_VALIDATION_ROWS:
        bounded_rows = loaded["rows"][:MAX_VALIDATION_ROWS]
        report = validate_dataset_rows(
            rows=bounded_rows,
            columns=loaded["columns"],
            required_columns=entry.required_columns,
        )
        d = report.to_dict()
        d["valid"] = False
        d["status"] = "partial_limit_exceeded"
        d["warnings"].append(
            f"Dataset exceeds {MAX_VALIDATION_ROWS}-row validation limit; only first {MAX_VALIDATION_ROWS} rows inspected (not fully validated)."
        )
        return {
            "dataset_id": dataset_id,
            "available_locally": True,
            "fully_validated": False,
            "validation": d,
        }

    report = validate_dataset_rows(
        rows=loaded["rows"],
        columns=loaded["columns"],
        required_columns=entry.required_columns,
    )
    d = report.to_dict()
    d["status"] = "validated" if d["valid"] else "invalid"
    return {
        "dataset_id": dataset_id,
        "available_locally": True,
        "fully_validated": d["valid"],
        "validation": d,
    }


@router.get("")
def list_datasets():
    items = _catalog.list_datasets()
    return {
        "total_datasets": len(items),
        "available_datasets": sum(1 for item in items if item["available_locally"]),
        "approved_datasets": sum(1 for item in items if item["approved_for_app"]),
        "datasets": items,
    }


@router.get("/{dataset_id}")
def get_dataset_metadata(dataset_id: str):
    try:
        return _catalog.get_metadata(dataset_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=f"Dataset '{dataset_id}' is not registered.") from exc


@router.get("/{dataset_id}/status")
def get_dataset_status(dataset_id: str):
    try:
        return evaluate_dataset_status(_catalog, dataset_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=f"Dataset '{dataset_id}' is not registered.") from exc
    except PermissionError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    except DatasetLoadError as exc:
        return {
            "dataset_id": dataset_id,
            "available_locally": True,
            "fully_validated": False,
            "validation": {"valid": False, "status": "error", "warnings": [], "errors": [str(exc)], "row_count": 0},
        }
