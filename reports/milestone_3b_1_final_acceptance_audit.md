# Milestone 3B.1 — Data Access, Station Eligibility & API Security Final Acceptance Audit

## 1. Station Eligibility Audit (Task 1)

Inspected `data/interim/station_registry.csv`, `backend/app/data/registry.py`, `backend/app/gis/geojson.py`, `backend/app/gis/spatial_validation.py`, and API routes.

- **Current Rule in `geojson.py`:** Excludes stations with invalid/missing coordinates or `verification_status == "excluded"` (`10` `EXCLUDED` stations omitted and listed in `metadata.excluded_stations`).
- **Exact GeoJSON Included Stations (`9 / 19`):**

| Station ID | Station Name | Verification Status | Raw Registry Status | Coordinate Valid | Inclusion Reason |
|---|---|---|---|---|---|
| `WS_AKHU_IF694` | Akhuapada | `confirmed` | `WATERSHED_ADJACENT_CWC_CONFIRMED` | `True` (20.917, 86.28) | Confirmed CWC/INDOFLOODS identity |
| `WS_JENA_IF759` | Jenapur | `confirmed` | `WATERSHED_ADJACENT_CWC_CONFIRMED` | `True` (20.89, 86.014) | Confirmed CWC/INDOFLOODS identity |
| `MH_MUND_MH03` | Munduli-Naraj | `probable` | `INDOFLOODS_1EVENT_ONLY` | `True` (20.449, 86.0) | Probable match (`gauge-734`, 1 event) |
| `MH_BASA_MH01` | Basantpur | `pending` | `PENDING_CWC_MANUAL_DOWNLOAD` | `True` (20.95, 83.65) | Valid coords & not `excluded` |
| `MH_TIKE_MH02` | Tikerpara | `pending` | `PENDING_CWC_MANUAL_DOWNLOAD` | `True` (20.633, 83.567) | Valid coords & not `excluded` |
| `MH_KANT_MH04` | Kantamal | `pending` | `PENDING_CWC_MANUAL_DOWNLOAD` | `True` (20.633, 83.733) | Valid coords & not `excluded` |
| `MH_HIRA_MH05` | Hirakud Dam | `pending` | `PENDING_CWC_MANUAL_DOWNLOAD` | `True` (21.524, 83.874) | Valid coords & not `excluded` |
| `MH_KESI_MH06` | Kesinga | `pending` | `PENDING_CWC_MANUAL_DOWNLOAD` | `True` (20.183, 83.217) | Valid coords & not `excluded` |
| `MH_SALE_MH07` | Salebhata | `pending` | `PENDING_CWC_MANUAL_DOWNLOAD` | `True` (20.967, 83.517) | Valid coords & not `excluded` |

- **Eligibility Qualification:** `geojson.py` currently includes `6` `pending` Mahanadi candidate stations alongside `2` `confirmed` and `1` `probable` station because their coordinates are valid and `status != "excluded"`. A valid coordinate alone does not establish verified telemetry identity. **Recommended Policy (for Milestone 3C UI):** Either filter `/api/v1/gis/stations` to `confirmed`/`probable` by default (with `?include_pending=true` optional) or render `pending` stations with a distinct unverified/candidate marker.

---

## 2. Dataset Access-Control Audit (Task 2)

- **Catalog Resolution Only:** `DatasetCatalog` resolves `dataset_id` strictly against `REGISTERED_DATASETS`. Unknown IDs, arbitrary paths, and path-traversal strings (`../`, `C:/...`) return `HTTP 404` (`test_security.py` passed).
- **No Raw Data Download Endpoints:** No endpoint returns raw CWC, INDOFLOODS, or IMD observation rows (`GET /api/v1/datasets/{dataset_id}/status` returns validation metadata only, never `"rows"`).
- **Qualification (`datasets.py` `/status` unbounded CSV read):** `get_dataset_status` calls `load_csv_rows(_catalog, dataset_id)` without a `limit` so it can validate all rows (`4,548` rows for `indofloods_events`). While safe at current file sizes (< 2 MB), adding a bounded validation cap (e.g., `limit=5000`) or restricting `/status` to `approved_for_app=True` datasets is recommended before larger files are registered.
- **Security Tests Added (`backend/tests/test_security.py`):** `3` new tests using temporary fixtures (`test_path_traversal_and_arbitrary_path_rejected`, `test_no_raw_data_rows_exposed_in_dataset_endpoints`, `test_bounded_csv_read_limit_and_offset`). During testing, `test_no_raw_data_rows_exposed_in_dataset_endpoints` caught a wrong `required_columns` entry (`"GaugeID"`) on `indofloods_events` in `catalog.py` (`floodevents_indofloods.csv` embeds gauge ID inside `EventID`); this was fixed to `("EventID", "Start Date", "End Date")`.

---

## 3. Full API Route Verification Table (Task 3)

Discrepancy resolved: **8** routes are implemented (`1` health + `3` datasets + `2` stations + `2` GIS). All **8** were live-probed under `uvicorn` on `127.0.0.1:8000`:

| Route | Method | Live Response Status |
|---|---|---|
| `/api/v1/health` | `GET` | **200 OK** |
| `/api/v1/datasets` | `GET` | **200 OK** |
| `/api/v1/datasets/station_registry` | `GET` | **200 OK** |
| `/api/v1/datasets/station_registry/status` | `GET` | **200 OK** |
| `/api/v1/stations` | `GET` | **200 OK** |
| `/api/v1/stations/WS_JENA_IF759` | `GET` | **200 OK** |
| `/api/v1/gis/stations` | `GET` | **200 OK** |
| `/api/v1/gis/stations/summary` | `GET` | **200 OK** |

---

## 4. Pytest Warning Investigation (Task 4)

- **Command:** `.\.venv\Scripts\python.exe -m pytest -v -W default` -> **`24 passed, 1 warning in 1.29s`**.
- **Exact Warning:** `starlette\testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.`
- **Source & Impact:** Originates inside `starlette==0.41.3` (dependency of `fastapi==0.115.6`) when paired with `anyio==4.16.0` during `TestClient` execution only. **Zero impact on runtime application behavior**; left unsuppressed for transparency.

---

## 5. Git & Research Integrity (Task 5)

- **Milestone 2J Manifest:** **`59 / 59` exact SHA-256 matches, `bad = 0`**. No raw or processed research files were modified.
- **Git Status & `git diff --check`:** `0` whitespace/conflict errors (`git diff --check` exited `0`); working tree contains Milestone 3B application additions/edits (`backend/`, `frontend/`, `reports/milestone_3b/`, `reports/milestone_3b_1_final_acceptance_audit.md`), uncommitted and unpushed.

---

## 6. Final Recommendation

**Decision:** **`ACCEPT WITH QUALIFICATIONS`**

Milestone 3B meets all functional, security, and research-integrity requirements. Two minor policy qualifications are documented for Milestone 3C (neither blocks acceptance):
1. Explicitly decide whether `/api/v1/gis/stations` should hide `pending` (`PENDING_CWC_MANUAL_DOWNLOAD`) stations by default or style them distinctly as unverified candidates on the Leaflet map.
2. Add a row-bound or `approved_for_app` guard on `GET /api/v1/datasets/{dataset_id}/status` before registering larger CSVs.
