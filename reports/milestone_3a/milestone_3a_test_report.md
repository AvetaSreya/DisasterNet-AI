# Milestone 3A — Test Report

- **Command:** `.\.venv\Scripts\python.exe -m pytest -v` (run in `backend/` with network/socket sandbox bypassed because `starlette.testclient.TestClient` creates a local `BlockingPortal` socket pair).
- **Test File:** `backend/tests/test_health.py`
- **Result:** **`1 passed, 1 warning in 0.42s`** (`test_health_endpoint` verified HTTP 200, JSON schema, `status == "healthy"`, `application == "DisasterNet AI"`, `version == "1.0.0"`).
- **Frontend Build Check:** `npm.cmd run build` -> **`0` errors (`35` modules transformed, `dist/` built in `1.51s`)**.
