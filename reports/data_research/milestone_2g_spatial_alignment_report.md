# Milestone 2G — Catchment Polygon & IMD Grid Spatial Alignment Report

## 1. Geometry & CRS Verification

All 6 included CWC stations have valid catchment boundary polygons in `data/raw/indofloods/catchments_shapefiles_indofloods.zip`.

- **Geometry Validity:** `6/6` polygons passed `shapely.is_valid` (`geometry_valid = True`); zero geometry repairs were needed.
- **Source CRS:** Geographic WGS-84 (`EPSG:4326`).
- **Projected CRS for Area Weights:** **`EPSG:6933`** (WGS 84 / NSIDC EASE-Grid 2.0 Global, equal-area projection). Degree-squared areas were not used.

## 2. Catchment Alignment Summary

Full tabular output is saved in [`milestone_2g_catchment_alignment.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/data_research/milestone_2g_catchment_alignment.csv).

| Station | Gauge ID | Geometry Valid | Polygon Area (km², `EPSG:6933`) | IMD Grid Covered Area (km²) | Grid Coverage (%) | Intersecting Cells | Nearest Cell (°N, °E) |
|---|---|---|---:|---:|---:|---:|---|
| **Anandpur** | `INDOFLOODS-gauge-739` | `True` | 8,571.944 | 8,571.944 | 100.0% | 22 | (21.25, 86.00) |
| **Jamsholaghat** | `INDOFLOODS-gauge-727` | `True` | 15,955.961 | 15,955.961 | 100.0% | 35 | (22.25, 86.75) |
| **Jenapur** | `INDOFLOODS-gauge-759` | `True` | 35,952.204 | 35,952.204 | 100.0% | 77 | (21.00, 86.00) |
| **Jamshedpur** | `INDOFLOODS-gauge-308` | `True` | 12,719.198 | 12,719.198 | 100.0% | 30 | (22.75, 86.25) |
| **Akhuapada** | `INDOFLOODS-gauge-694` | `True` | 10,110.248 | 10,110.248 | 100.0% | 26 | (21.00, 86.25) |
| **Rajghat** | `INDOFLOODS-gauge-731` | `True` | 18,599.713 | 18,599.713 | 100.0% | 43 | (21.75, 87.25) |

All 6 catchments lie 100.0% inside the IMD $0.25^\circ \times 0.25^\circ$ grid with zero out-of-grid cells.
