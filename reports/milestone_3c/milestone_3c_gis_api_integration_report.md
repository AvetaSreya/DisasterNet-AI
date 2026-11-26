# Milestone 3C — GIS API Integration Report

- **Service Function (`frontend/src/services/api.js`):** Updated `fetchGisStations(includePending = false)` to call `GET /api/v1/gis/stations` by default and `GET /api/v1/gis/stations?include_pending=true` when `Show pending candidate stations` is enabled.
- **Live Backend Probes (`uvicorn` on `127.0.0.1:8000`):**
  - `GET /api/v1/gis/stations` -> **`200 OK`** (`3,854` bytes; `3` features: `WS_AKHU_IF694`, `WS_JENA_IF759`, `MH_MUND_MH03`)
  - `GET /api/v1/gis/stations?include_pending=true` -> **`200 OK`** (`5,019` bytes; `9` features: `2` `confirmed`, `1` `probable`, `6` `pending`)
  - `GET /api/v1/gis/stations/summary` -> **`200 OK`** (`2,889` bytes)
  - `GET /api/v1/stations` -> **`200 OK`** (`9,650` bytes)
  - `GET /api/v1/health` -> **`200 OK`** (`69` bytes)
- **No Duplicate Requests:** `DataManagementSection.jsx` uses `fetchGisSummary()`, while `GISSection.jsx` owns `fetchGisStations(showPending)`.
