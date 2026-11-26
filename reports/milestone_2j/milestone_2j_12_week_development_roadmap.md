# Milestone 2J — 12-Week System Development Roadmap

**Team:** 3 members | **Window:** 12 weeks | **Goal:** End-to-end research prototype of DisasterNet AI.

## Proposed Role Split

- **Member A (Data Engineering, Forecasting & Backend):** FastAPI core, SQLite schemas, data ingestion, Forecasting Research Module (`Persistence`, `Residual_RF_MAE`, `Residual_Ridge`), API tests.
- **Member B (GIS, Spatial Processing & Evacuation Routing):** GeoPandas/Shapely/Rasterio layers, vulnerability indicators, OSMnx road-network extraction, NetworkX shortest-path & alternative routing.
- **Member C (Frontend, Dashboard & Emergency Resource Management):** React + Leaflet/React-Leaflet dashboard, station/forecast charts, shelter & inventory SQLite CRUD/allocation APIs, UI integration.

## Schedule & Dependencies

| Weeks | Phase | Key Deliverables | Lead / Shared |
|---|---|---|---|
| **1–2** | **Backend & Data Foundation** | Clean app directory structure, FastAPI skeleton, SQLite schema, station/threshold & Milestone 2G/2I dataset ingestion, OpenAPI contracts | **Lead:** A \| **Shared:** B, C (API contracts) |
| **3–4** | **GIS Foundation** | Study-area GeoJSONs (4 primary stations + catchments), river/admin boundaries, vulnerability indicator layer, GIS API endpoints | **Lead:** B \| **Shared:** C (map layer specs) |
| **5–6** | **Forecasting Integration** | Experimental `Persistence` + `Residual_RF_MAE` + `Residual_Ridge` service, `/forecast` API, water-level + threshold charts, uncertainty/freshness banner | **Lead:** A \| **Shared:** C (forecast UI) |
| **7–8** | **Evacuation Routing** | OSMnx road graph build, NetworkX shortest-path + k-alternative routes, `/route` API, planning-estimate disclaimer, route overlay on Leaflet | **Lead:** B \| **Shared:** C (route UI) |
| **9–10** | **Emergency Resource Management** | Shelter/medical facility & relief inventory SQLite tables, allocation/prioritization logic, resource status APIs & dashboard panels | **Lead:** C \| **Shared:** A (SQLite/API review) |
| **11** | **Integration & Testing** | Full backend/frontend integration, pytest API suite, route & GIS validation tests, end-to-end smoke tests | **All (A, B, C)** |
| **12** | **Finalization** | Bug fixes, latency/performance checks, user & technical documentation, final project report, presentation & demo | **All (A, B, C)** |
