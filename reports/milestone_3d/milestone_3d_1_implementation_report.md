# Milestone 3D.1 — Catchment Boundaries & Historical Station Observation Visualization Report

**Project:** DisasterNet AI  
**Branch:** `main` (HEAD `ae5c5ab5f72f59f4191191458e2c8053e4d0d878`, no commit/push performed)  
**Scope:** Research-oriented GIS visualization extending Milestone 3C with verified INDOFLOODS catchment boundaries and bounded historical daily water-level context.

## 1. Derived GIS Data Artifact
- Generated `data/application/eligible_catchments.geojson` (103,484 bytes) via `scripts/milestone_3d/build_eligible_catchments_geojson.py` using `geopandas` + `shapely.make_valid` (system Python).
- Contains **3** verified catchment polygons (`EPSG:4326`, simplified to `0.002` deg with topology preserved):
  - `INDOFLOODS-gauge-694` (`WS_AKHU_IF694`, Akhuapada, `confirmed`)
  - `INDOFLOODS-gauge-759` (`WS_JENA_IF759`, Jenapur, `confirmed`)
  - `INDOFLOODS-gauge-734` (`MH_MUND_MH03`, Munduli-Naraj, `probable`; raw shapefile geometry repaired via `make_valid`)
- Registered as `"eligible_catchments"` (`READ_ONLY`, `approved_for_app=True`) in `backend/app/data/catalog.py`.

## 2. Backend Services & Endpoints
- `backend/app/gis/catchments.py` (`CatchmentService`): validates GeoJSON `FeatureCollection` structure, polygon ring counts, coordinate bounds (`[-180, 180]`, `[-90, 90]`), and filters out any non-eligible (`pending`/`excluded`) catchments.
- `backend/app/data/observations.py` (`HistoricalObservationService`): read-only bounded queries over `daily_max_water_level` (`data/processed/milestone_2d_1_daily_max_water_level.csv`), rejecting unknown or `excluded` stations (`404`), enforcing `1 <= limit <= 200`, and returning `available: false` (`status: "unavailable"`) when a station has no CWC series (`MH_MUND_MH03`, `pending` stations).
- Added 5 routes to `backend/app/api/routes/gis.py`:
  - `GET /api/v1/gis/catchments`
  - `GET /api/v1/gis/catchments/summary`
  - `GET /api/v1/gis/catchments/{catchment_id}`
  - `GET /api/v1/gis/stations/{station_id}/historical-observations`
  - `GET /api/v1/gis/stations/{station_id}/observation-summary`

## 3. Frontend GIS Map & Panels
- `frontend/src/services/api.js`: added `fetchCatchments`, `fetchCatchmentSummary`, `fetchHistoricalObservations`, `fetchObservationSummary`.
- `frontend/src/components/StationControls.jsx`: added `Show catchment boundaries` toggle, catchment count in summary bar, and explicit research-only disclaimer.
- `frontend/src/components/StationMap.jsx`: renders `<GeoJSON>` catchment polygons inside `<Pane name="catchments" style={{ zIndex: 350 }}>` beneath station markers, with confirmed vs. probable styling, tooltips, click selection, and legend entries.
- `frontend/src/components/ObservationPanel.jsx` & `frontend/src/components/GISSection.jsx`: added Catchment Details panel (with `"View Associated Station & Observations"` action) and Historical Water-Level Context panel (date range, min/mean/max WL, station-specific warning/danger thresholds with scope note, and latest 15 daily observations table).

## 4. Verification
- **Backend pytest (`backend/.venv\Scripts\python.exe -m pytest -v -W default`):** `35 passed, 1 warning in 1.62s` (all 26 existing tests + 9 new tests in `tests/test_catchments.py` and `tests/test_historical_observations.py`).
- **Frontend production build (`npm.cmd run build`):** `85 modules transformed`, built in `3.12s` with 0 errors.
- **Browser UI verification (`http://127.0.0.1:5173`):** 0 console errors, 3 catchment polygons and 3 default markers (`2` confirmed, `1` probable; `9` markers with pending enabled), toggle verified (`3` -> `0` -> `3`), Akhuapada historical observations (`78 days`, `2014-06-16 to 2014-09-26`, warning/danger `17.83 / 17.83 m`) and Munduli-Naraj unavailable notice verified.
- **Preserved Reports:** All 4 pre-existing untracked reports retained exact SHA-256 hashes; no raw/processed datasets modified; no `git add`/`commit`/`push` executed.
