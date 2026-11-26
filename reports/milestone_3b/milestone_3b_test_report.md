# Milestone 3B — Automated Test Report

- **Command:** `.\.venv\Scripts\python.exe -m pytest -v` (in `backend/`, with `BypassSandbox: true` for `TestClient` `BlockingPortal` sockets).
- **Test Suites Executed:**
  - `tests/test_health.py` (`1` test)
  - `tests/test_datasets.py` (`7` tests: valid registration, unknown dataset, missing file, valid CSV, malformed CSV, missing columns, empty dataset)
  - `tests/test_stations.py` (`5` tests: registry loading, lookup by ID, unknown ID, duplicate ID detection, verification status breakdown)
  - `tests/test_gis.py` (`5` tests: valid coord, invalid lat, invalid lon, missing coord, GeoJSON generation + exclusion + summary)
  - `tests/test_api_routes.py` (`3` tests: `/datasets*`, `/stations*`, `/gis/stations*` + `404` handling)
- **Result:** **`21 passed, 1 warning in 1.43s`** (`0` failed).
- **Frontend Build:** `npm.cmd run build` -> **`0` errors (`1.54s`)**.
