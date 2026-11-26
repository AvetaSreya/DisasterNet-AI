# Milestone 2J — System & Technology Architecture (Milestone 3 Transition)

## 1. System Modules (DisasterNet AI)

1. **Module 1 — Data Management:** Water-level observations, IMD gridded rainfall, station metadata, catchment/admin boundaries, QC validation, and dataset version tracking (SQLite + file-based GeoJSON/CSV/Parquet storage).
2. **Module 2 — Flood Forecasting Research Module:** Serves the **Persistence baseline**, **experimental `Residual_RF_MAE`** and **`Residual_Ridge`** estimates, station-specific warning/danger thresholds, and mandatory **research-only / data-freshness / uncertainty indicators** (never labelled as official flood warnings).
3. **Module 3 — GIS Vulnerability Assessment:** Study-area map, river/waterbody layers, administrative boundaries, gauge/catchment locations, and exposure/vulnerability indicators (subject to verified data availability).
4. **Module 4 — Evacuation Route Optimization:** Road-network graph (`OSMnx` + `NetworkX`), origin/destination selection, shortest-path & alternative route calculation, and map visualization. **Routes are explicitly labelled as planning estimates** whenever live road-closure or flood-depth telemetry is unavailable.
5. **Module 5 — Emergency Resource Management:** SQLite-backed shelter records, medical facilities, relief inventory, basic allocation/prioritization, and timestamped stock/status updates (using verified or explicitly marked sample/planning records — never fabricated real-time stock).
6. **Module 6 — Interactive Dashboard:** React + Leaflet / React-Leaflet map interface integrating station monitoring, experimental forecast charts, GIS vulnerability layers, evacuation routes, emergency resources, and data-freshness banners.

## 2. Technology Stack

- **Backend:** Python, FastAPI, Pandas, NumPy, scikit-learn, GeoPandas, Shapely, Rasterio, OSMnx, NetworkX, SQLite + file-based storage (no PostgreSQL/PostGIS or cloud orchestration in Phase 1).
- **Frontend:** React, JavaScript, Leaflet / React-Leaflet, HTML, CSS.

## 3. Architecture Diagram

```mermaid
flowchart LR
    subgraph Sources["1. Data Sources"]
        CWC["CWC Telemetry CSVs"]
        IMD["IMD 0.25° Rainfall (.grd)"]
        INDO["INDOFLOODS Metadata & Catchments"]
        OSM["OpenStreetMap Road & Admin GIS"]
    end

    subgraph Processing["2. Data Processing & Storage"]
        DP["QC, Aggregation & Catchment Weights (Pandas / GeoPandas / Rasterio)"]
        DB[("SQLite + File Store (CSV / GeoJSON)")]
    end

    subgraph Backend["3. FastAPI Backend Services"]
        API["FastAPI REST Gateway"]
        FM["4. Forecasting Research Module (Persistence, Residual_RF_MAE, Residual_Ridge)"]
        GIS["5. GIS & Vulnerability Module (GeoPandas / Shapely)"]
        ROUTE["6. Evacuation Routing (OSMnx / NetworkX)"]
        RES["7. Emergency Resource Management (SQLite CRUD & Allocation)"]
    end

    subgraph Frontend["8. React + Leaflet Dashboard"]
        UI["Map View, Station Charts, Forecast Uncertainty Banner, Routes & Shelters"]
    end

    CWC --> DP
    IMD --> DP
    INDO --> DP
    OSM --> DP
    DP --> DB
    DB --> API
    API --> FM
    API --> GIS
    API --> ROUTE
    API --> RES
    FM --> UI
    GIS --> UI
    ROUTE --> UI
    RES --> UI
```
