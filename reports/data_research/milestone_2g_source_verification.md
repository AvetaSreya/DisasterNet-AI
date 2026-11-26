# Milestone 2G — Workspace & Source Verification

- **Active Workspace:** `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet`
- **IMD 2020 Source Location:** `D:\DisasterNet-AI\data\raw\imd\rain\2020.grd` (verified via Milestone 2F checksum manifest; not copied or overwritten)
- **IMD 2014, 2019, 2021–2025 Location:** `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain`
- **All 8 IMD Checksums Match Manifest:** **YES**
- **All 6 Catchment Polygons Present:** **YES** (`C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\indofloods\catchments_shapefiles_indofloods.zip`)
- **Regression Pairs Source:** `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\processed\milestone_2d_1_regression_pairs.csv` (`2991` rows, SHA-256 `9a193e0f0f4bee2eee78c2d9a3bcb3cf61c73e852b698b06cdd2856ca17bb072`)
- **Station Inclusion Register:** `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\reports\data_research\milestone_2d_1_station_inclusion_register.csv` (`9` rows)

## IMD Checksum Verification

| Year | Verified Path | Size (bytes) | SHA-256 (prefix) | Matches 2F Manifest | Present in Other Workspace |
|---:|---|---:|---|---|---|
| 2014 | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2014.grd` | 25,425,900 | `1e89531d9772acbd` | **PASS** | No |
| 2019 | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2019.grd` | 25,425,900 | `dfb714184e16624c` | **PASS** | No |
| 2020 | `D:\DisasterNet-AI\data\raw\imd\rain\2020.grd` | 25,495,560 | `e19532760221e687` | **PASS** | No |
| 2021 | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2021.grd` | 25,425,900 | `7f5128e82aa6d362` | **PASS** | No |
| 2022 | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2022.grd` | 25,425,900 | `9cd1654631ed918f` | **PASS** | No |
| 2023 | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2023.grd` | 25,425,900 | `f308b916a4a2a57a` | **PASS** | No |
| 2024 | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2024.grd` | 25,495,560 | `09d3c89a084f13f3` | **PASS** | No |
| 2025 | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2025.grd` | 25,425,900 | `b4fa5ffb389496c0` | **PASS** | No |

## Catchment Polygon Verification

| Station | Gauge ID | Shapefile Entry | Present |
|---|---|---|---|
| Anandpur | `INDOFLOODS-gauge-739` | `catchments_shapefiles_indofloods/INDOFLOODS-gauge-739.shp` | **PASS** |
| Jamsholaghat | `INDOFLOODS-gauge-727` | `catchments_shapefiles_indofloods/INDOFLOODS-gauge-727.shp` | **PASS** |
| Jenapur | `INDOFLOODS-gauge-759` | `catchments_shapefiles_indofloods/INDOFLOODS-gauge-759.shp` | **PASS** |
| Jamshedpur | `INDOFLOODS-gauge-308` | `catchments_shapefiles_indofloods/INDOFLOODS-gauge-308.shp` | **PASS** |
| Akhuapada | `INDOFLOODS-gauge-694` | `catchments_shapefiles_indofloods/INDOFLOODS-gauge-694.shp` | **PASS** |
| Rajghat | `INDOFLOODS-gauge-731` | `catchments_shapefiles_indofloods/INDOFLOODS-gauge-731.shp` | **PASS** |
