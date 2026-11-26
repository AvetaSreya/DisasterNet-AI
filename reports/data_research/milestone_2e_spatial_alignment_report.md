# Milestone 2E — Station-to-IMD Spatial Alignment Report

## 1. Summary

All 6 included CWC stations lie inside the IMD $0.25^\circ \times 0.25^\circ$ gridded rainfall domain (`6.5°N–38.5°N`, `66.5°E–100.0°E`), and all 6 nearest grid cells contain `366/366` valid land rainfall values in `2020.grd`. Full station metrics are recorded in [`milestone_2e_station_rainfall_alignment.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/data_research/milestone_2e_station_rainfall_alignment.csv).

## 2. Comparison of Spatial Aggregation Methods (2020 Verification)

| Station | Gauge ID | CWC Coords (°N, °E) | Nearest Grid (°N, °E) | Dist (km) | Catchment Area (km²) | Catchment Cells | **A: Nearest Cell (mm)** | **B: 3×3 Local Mean (mm)** | **C: Catchment-Weighted (mm)** | Daily Corr ($r$: A vs C) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Anandpur** | `INDOFLOODS-gauge-739` | 21.2111, 86.1206 | 21.25, 86.00 | 13.22 | 8,571.9 | 22 | 1,812.6 | 1,652.6 | 1,646.5 | 0.7811 |
| **Jamsholaghat** | `INDOFLOODS-gauge-727` | 22.2197, 86.7167 | 22.25, 86.75 | 4.81 | 15,956.0 | 35 | 1,731.8 | 1,735.8 | 1,400.7 | 0.7241 |
| **Jenapur** | `INDOFLOODS-gauge-759` | 20.8789, 86.0144 | 21.00, 86.00 | 13.55 | 35,952.2 | 77 | 1,809.3 | 1,784.7 | 1,583.1 | **0.5879** |
| **Jamshedpur** | `INDOFLOODS-gauge-308` | 22.8156, 86.2161 | 22.75, 86.25 | 8.08 | 12,719.2 | 30 | 1,560.6 | 1,467.8 | 1,346.0 | 0.6926 |
| **Akhuapada** | `INDOFLOODS-gauge-694` | 20.9169, 86.2797 | 21.00, 86.25 | 9.74 | 10,110.2 | 26 | 1,691.8 | 1,774.1 | 1,661.5 | 0.7110 |
| **Rajghat** | `INDOFLOODS-gauge-731` | 21.7678, 87.1642 | 21.75, 87.25 | 9.08 | 18,599.7 | 43 | 1,644.4 | 1,651.8 | 1,441.6 | 0.7401 |

*Note on Rajghat 3×3 neighborhood:* Only 7 of 9 cells in the 3×3 neighborhood are valid land cells (2 southeast coastal/Bay of Bengal cells are `-999.0` missing).

## 3. Hydrological Assessment

1. **Single-Cell Limitation:** Because these catchments span **8,572 km² to 35,952 km²** (22 to 77 IMD $0.25^\circ$ cells), a single station-centred grid cell (~700 km²) captures only **2%–5%** of the contributing drainage area. At **Jenapur** (35,952 km²), daily correlation between nearest-cell rainfall and catchment-area-weighted rainfall is only **$r = 0.5879$** (and $0.6926$ at Jamshedpur).
2. **Catchment-Area-Weighted Rainfall is Feasible:** Valid INDOFLOODS catchment polygons (`catchments_shapefiles_indofloods.zip`) and GIS libraries (`geopandas`, `shapely`) are present in the workspace for all 6 stations.
3. **Recommendation:** Use **Option C (Catchment-Area-Weighted Mean Rainfall)** as the primary spatial aggregation method, optionally paired with **Option A / B** (local gauge-vicinity rainfall) to capture downstream/local storm intensity near the outlet.
