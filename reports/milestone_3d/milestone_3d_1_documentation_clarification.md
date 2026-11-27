# Milestone 3D.1 — Documentation Clarification

**Project:** DisasterNet AI  
**Workspace:** `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\`  
**Git Branch / HEAD:** `main` / `ae5c5ab5f72f59f4191191458e2c8053e4d0d878`  
**Scope:** Narrowly scoped documentation clarification based on the accepted Milestone 3D.1 technical verification.

---

## A. Catchment Association Confidence

The three displayed catchment boundary polygons in `data/application/eligible_catchments.geojson` correspond to the following station-catchment associations from `data/interim/station_registry.csv`:

| Catchment | Station | Association status |
|---|---|---|
| `INDOFLOODS-gauge-694` | `WS_AKHU_IF694` (Akhuapada) | Confirmed |
| `INDOFLOODS-gauge-759` | `WS_JENA_IF759` (Jenapur) | Confirmed |
| `INDOFLOODS-gauge-734` | `MH_MUND_MH03` (Munduli-Naraj) | Probable |

- The Munduli-Naraj (`MH_MUND_MH03`) association remains **Probable** because its registry classification in `data/interim/station_registry.csv` is `INDOFLOODS_1EVENT_ONLY`.
- Having a valid catchment polygon geometry does not independently establish a confirmed station-catchment association.

## B. Basin Context

- **Akhuapada (`WS_AKHU_IF694`):** belongs to the **Baitarani / Brahmani–Baitarani** context (`river_name: Baitarani`, `basin_name: Brahmani and Baitarni`).
- **Jenapur (`WS_JENA_IF759`):** belongs to the **Brahmani / Brahmani–Baitarani** context (`river_name: Brahmani`, `basin_name: Brahmni - Baitarni`).
- **Munduli-Naraj (`MH_MUND_MH03`):** belongs to the **Mahanadi** context (`river_name: Mahanadi`, `basin_name: Mahanadi`).

Accordingly, the three displayed polygons do **not** all represent the Mahanadi basin, and this catchment visualization is not a Mahanadi-only dataset.

## C. CRS Provenance and Qualification

- **Jenapur (`INDOFLOODS-gauge-759`):** source shapefile in `data/raw/indofloods/catchments_shapefiles_indofloods.zip` already resolved to `EPSG:4326`.
- **Akhuapada (`INDOFLOODS-gauge-694`) and Munduli-Naraj (`INDOFLOODS-gauge-734`):** source shapefiles carried geographic WGS 84 WKT metadata (`GEOGCS["unknown",DATUM["WGS_1984",...]]`) without resolving to an EPSG authority code (`to_epsg() == None`).
- **CRS Standardization:** `scripts/milestone_3d/build_eligible_catchments_geojson.py` standardized CRS metadata using `to_crs(epsg=4326)` based on the source WKT. Because the source coordinates were already geographic WGS 84 degrees, the coordinate values remained numerically unchanged (CRS standardization based on source WKT rather than a reprojection across datums or projections).
- **Post-Simplification Validity:** All three resulting GeoJSON `Polygon` geometries in `data/application/eligible_catchments.geojson` passed validity checks (`is_valid == True`) after topology-preserving simplification (`0.002` deg), with `INDOFLOODS-gauge-734` repaired prior to simplification via `shapely.make_valid`.

## D. Warning and Danger Threshold Provenance

- Akhuapada's warning and danger levels are both independently recorded as **`17.83` m** in `data/raw/indofloods/metadata_indofloods.csv` (row `INDOFLOODS-gauge-694`, `Station: Akhuapada`) under the columns:
  - `Warning Level` (`17.83`)
  - `Danger Level` (`17.83`)
- Both values are carried into `data/processed/milestone_2d_1_daily_max_water_level.csv` (`warning_level_m` and `danger_level_m`), and the backend (`backend/app/data/observations.py`) and frontend (`frontend/src/components/ObservationPanel.jsx`) read the two source fields independently rather than manufacturing the danger threshold by copying the warning threshold.

## E. Historical Observation Provenance

Verified Akhuapada observations in `data/processed/milestone_2d_1_daily_max_water_level.csv` (`station_label == "Akhuapada"`):

- **Record count:** `78` daily records
- **Date range:** `2014-06-16` to `2014-09-26`
- **Minimum:** `15.55` m
- **Mean:** `17.047308` m (displayed as `17.047` m in the summary response)
- **Maximum:** `20.62` m
- **Missing dates:** `25` calendar dates within the `103`-day interval (`2014-06-16` to `2014-09-26`) have no observation row; missing dates are **not** converted to zero.
- **Display ordering:** The latest `15` observations are displayed **newest-first** in the frontend (`frontend/src/components/ObservationPanel.jsx`).

This dataset provides **historical observed data only**—it is not a live telemetry feed and not a flood forecast.

## F. Integrity Verification

Completed Milestone 2J checksum verification against `reports/milestone_2j/milestone_2j_checksum_manifest.csv`:
- **Manifest entries:** `59`
- **Exact matches:** `59`
- **Mismatches:** `0`
- **Missing files:** `0`
- **Unchecked files:** `0`

The four previously preserved untracked reports retained their recorded SHA-256 hashes during the technical verification:
- `reports/git/milestone_3b_3_documentation_publication_report.md`: `03184aa9f7c3cf221052e80c50943585d6c51434943ce8916fe7e729a6d98c61`
- `reports/git/milestone_3c_prepublication_audit.md`: `c75fbc17a7c17dfea4ee07a0a56901a12f326bb4bcb51b7f184dd125adbbc3d9`
- `reports/git/milestone_3c_publication_verification.md`: `56b775a807ac79aef963707554fb6afd0a4c7d023a608860d053f259dc476cfd`
- `reports/milestone_3d/milestone_3d_requirements_and_feasibility_audit.md`: `5b7de874d7a424e13706020a79cf83752bd8f048cc09f3b3c61c1bea7f5ca1ab`

## G. Acceptance Qualification

Milestone 3D.1 is **accepted with qualifications**:
- The two Brahmani–Baitarani associations (`WS_AKHU_IF694` and `WS_JENA_IF759`) are **Confirmed**.
- The Munduli-Naraj association (`MH_MUND_MH03`) remains **Probable**.
- CRS metadata was **standardized based on source WKT** to `EPSG:4326` without altering geographic coordinate values.
- Displayed thresholds and historical observations have been traced directly to their upstream source data (`metadata_indofloods.csv` and `milestone_2d_1_daily_max_water_level.csv`).
- The visualization is **research-oriented only** and must not be represented as an operational flood warning or forecasting system.
