# Milestone 3B.2 — Final Acceptance Report (Station Eligibility & Bounded Validation)

## 1. Files Changed
- `backend/app/gis/geojson.py` — Added `include_pending: bool = False` default eligibility filter and `eligibility_tier` / `is_verified` properties.
- `backend/app/gis/spatial_validation.py` — Passed `include_pending` through `build_gis_summary`.
- `backend/app/api/routes/gis.py` — Added `include_pending: bool = Query(default=False)` to `/api/v1/gis/stations` and `/api/v1/gis/stations/summary`.
- `backend/app/api/routes/datasets.py` — Added `MAX_VALIDATION_ROWS = 5000`, `MAX_VALIDATION_BYTES = 5 MB`, `fully_validated` flag, and `HTTP 403` guard for `approved_for_app=False` raw research archives.
- `backend/tests/test_gis.py`, `backend/tests/test_api_routes.py`, `backend/tests/test_security.py` — Expanded automated test coverage (`26` total tests).

## 2. Station Eligibility Policy (Before vs. After)
- **Before (Milestone 3B):** `/api/v1/gis/stations` excluded only `excluded` and invalid-coordinate stations, inadvertently including `6` `pending` Mahanadi candidate stations by default (`9` included, `10` excluded).
- **After (Milestone 3B.2):**
  - **Default (`include_pending=false`):** Includes **`3`** stations (`2` `confirmed`, `1` `probable`); excludes **`16`** (`6` `pending` + `10` `excluded`).
  - **Opt-In (`include_pending=true`):** Includes **`9`** stations (`confirmed`, `probable`, and `pending` tagged `eligibility_tier = "pending_candidate"`, `is_verified = False`); `10` `excluded` stations **never** appear.

### Exact Default GeoJSON Stations (`3` Included)

| Station ID | Station Name | `verification_status` | `eligibility_tier` | `is_verified` |
|---|---|---|---|---|
| `WS_AKHU_IF694` | Akhuapada | `confirmed` | `confirmed` | `True` |
| `WS_JENA_IF759` | Jenapur | `confirmed` | `confirmed` | `True` |
| `MH_MUND_MH03` | Munduli-Naraj | `probable` | `probable` | `False` |

## 3. Bounded Dataset Status Validation
- **Limits:** `MAX_VALIDATION_ROWS = 5,000` rows and `MAX_VALIDATION_BYTES = 5 MB`.
- **Oversized Behavior:** Datasets exceeding the cap (e.g., `daily_catchment_rainfall` at `17,532` rows) return `fully_validated = False`, `validation.valid = False`, `validation.status = "partial_limit_exceeded"`, and an explicit warning (never silently reported as fully validated).
- **Raw Research Archives:** Datasets with `approved_for_app = False` (`indofloods_events`, `indofloods_metadata`, `cwc_stations_enumerated`, `imd_rainfall_archive`) return **`HTTP 403 Forbidden`** on `/datasets/{dataset_id}/status`.

## 4. Verification Results
- **Backend Pytest (`.\.venv\Scripts\python.exe -m pytest -v -W default`):** **`26 passed, 1 warning in 1.32s`** (`0` failed; same benign `starlette.testclient` `BlockingPortal` `DeprecationWarning`).
- **Frontend Build (`npm.cmd run build`):** **`0` errors** (`36` modules transformed, `1.56s`).
- **Live FastAPI Probes (`uvicorn` on `127.0.0.1:8000`):**
  - `200 OK`: `/api/v1/health`, `/datasets`, `/datasets/station_registry`, `/datasets/station_registry/status`, `/datasets/daily_catchment_rainfall/status`, `/stations`, `/stations/WS_JENA_IF759`, `/gis/stations`, `/gis/stations?include_pending=true`, `/gis/stations/summary`.
  - `403 Forbidden`: `/api/v1/datasets/indofloods_events/status`.
- **Milestone 2J Checksum Manifest:** **`59 / 59` exact SHA-256 matches (`bad = 0`)**.
- **`git diff --check`:** Exited `0` (no whitespace/conflict errors); uncommitted Milestone 3B/3B.1/3B.2 changes remain cleanly isolated in `backend/`, `frontend/`, `reports/milestone_3b*`.

## 5. Final Recommendation

**Decision:** **`ACCEPT`**

Both Milestone 3B.1 qualifications are fully resolved. Ready for your review and approval before committing Milestone 3B–3B.2 and proceeding to **Milestone 3C**.
