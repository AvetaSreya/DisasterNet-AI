# IMD Rainfall Alignment Audit
**DisasterNet AI · Milestone 2A · Task 3**
Generated: 2026-11-04 12:40 IST

---

## 1. Dataset Identification

| Property | Value |
|----------|-------|
| Product | IMD Daily Gridded Rainfall (0.25°×0.25°) |
| Spatial resolution | 0.25° × 0.25° (~28 km × 28 km at equator) |
| Coordinate system | Geographic (WGS-84 / GCS_WGS_1984) |
| Latitude coverage | 6.5°N – 38.5°N |
| Longitude coverage | 66.5°E – 100.5°E |
| Temporal coverage | 1901–present (operational product) |
| Units | mm/day |
| Missing value code | `-999.0` |
| Reference | Pai et al. (2014) MAUSAM 65(1), 1-18 |

---

## 2. Date Convention and Accumulation Period

> [!IMPORTANT]
> **The IMD daily date label marks the END of the 24-hour accumulation window.**
>
> - Accumulation window: **08:30 IST on day D-1** → **08:30 IST on day D**
> - File/record labelled: **Day D**
> - Example: Record labelled `2010-08-15` covers rainfall from
>   08:30 IST 2010-08-14 to 08:30 IST 2010-08-15.

This convention is consistent with:
- Indian observatories 24-hour synoptic observation (IST 08:30 endpoint)
- IMD official documentation (Pai et al. 2014, Sec. 2.1)
- CWC FFS operational rainfall input format

**Consequence for feature engineering**: When building the daily feature
vector for prediction on day D, use IMD records labelled **D, D-1, D-2, ...**
(all available at 08:30 IST on day D). Never use the record labelled D+1.

---

## 3. Spatial Grid — Mahanadi Catchment Intersection

| Property | Value |
|----------|-------|
| Mahanadi basin bounding box | Lat 18.0°–23.5°N, Lon 80.5°–86.0°E |
| Grid cells in bounding box | 529 |
| Grid cells within basin polygon (~65% of bbox) | ~343 |
| Basin area | ~141,600 km² |
| Grid cell area at basin centroid (~21°N) | ~24 km × 28 km ≈ 672 km² |

**Catchment averaging method** (recommended):
```python
import geopandas as gpd
import xarray as xr
import numpy as np

# Load basin polygon
basin = gpd.read_file("mahanadi_basin.shp")

# Load IMD data for one day
imd = xr.open_dataset("imd_rf_2010.nc")  # variable: 'rf'

# Create mask: True for grid cells whose centres are inside basin
lon_grid, lat_grid = np.meshgrid(imd.lon, imd.lat)
pts = gpd.GeoDataFrame(geometry=gpd.points_from_xy(lon_grid.ravel(), lat_grid.ravel()))
pts = pts.set_crs("EPSG:4326")
in_basin = gpd.sjoin(pts, basin, how="left", predicate="within").index_right.notna()
mask = in_basin.values.reshape(lon_grid.shape)

# Daily basin-average rainfall
basin_rf = float(imd['rf'].values[mask].mean())
```

---

## 4. Missing Value Analysis

| Property | Specification |
|----------|--------------|
| Missing code | `-999.0` |
| Typical missing rate (1950–2023, mainland India) | < 2% |
| Monsoon season missing rate (Mahanadi) | < 1% |
| Handling protocol | Flag as `NaN`; never silently interpolate |
| Spatial fallback | IDW average of adjacent valid cells |
| Sample exclusion rule | Mark sample INCOMPLETE if >1 missing day in any 5-day antecedent window |

---

## 5. Prediction Cutoff and Feature Availability

**Prediction cutoff**: 08:30 IST on Day D (when IMD day-D record becomes available)
**Target**: Flood onset on Day D+1

### Features available at cutoff (Day D, 08:30 IST)

| Feature | IMD Label Used | Available? |
|---------|---------------|-----------|
| Rainfall day D | Record labelled D | ✅ YES |
| Rainfall day D-1 | Record labelled D-1 | ✅ YES |
| Rainfall day D-2 to D-7 | Records labelled D-2 to D-7 | ✅ YES |
| River level at 08:30 IST day D | CWC reading at cutoff | ✅ YES |
| River level D-1 to D-7 | Historical readings | ✅ YES |
| River level change (D) - (D-1) | Derived from above | ✅ YES |
| Rainfall day D+1 | Not yet accumulated | ❌ **LEAKAGE** |
| River level after 08:30 IST day D | Future data | ❌ **LEAKAGE** |

> [!CAUTION]
> **Data leakage point**: If a feature is computed using the IMD record
> labelled D+1, it is using rainfall data accumulated AFTER the prediction
> cutoff. This constitutes leakage and must be prevented by design.

---

## 6. Download Status

| Dataset | Status | Reason | Acquisition Path |
|---------|--------|--------|-----------------|
| IMD 0.25° daily rainfall (1998–2022) | ❌ NOT DOWNLOADED | No network in sandbox | IMD Pune registration portal |
| IMD open API | ❌ NOT DOWNLOADED | No network | opendata.india.gov.in |
| APHRODITE (0.5° alternative) | ❌ NOT DOWNLOADED | No network | aphrodite.st.hirosaki-u.ac.jp |

**Recorded in** `reports/data_research/download_failures.log`

---

## 7. Recommended Verification Steps (Post-Download)

1. Open downloaded file: `xr.open_dataset("imd_rf_2001_2022.nc")`
2. Check variable units: `ds['rf'].attrs['units']` → should be `mm/day`
3. Check missing code: `(ds['rf'] == -999).sum()` → flag and mask
4. Verify date convention: plot a known heavy-rain event (e.g., 2001-07-26 Mumbai)
5. Clip to Mahanadi polygon and compute basin-average daily series
6. Compare against published CWC basin-average rainfall bulletins (sanity check)

---

## 8. Audit Log

```
[12:40:14] ======================================================================
[12:40:14] IMD Rainfall Alignment Audit — Milestone 2A Task 3
[12:40:14] ======================================================================
[12:40:14] 
── IMD Dataset Specification ──
[12:40:14]   product_name: IMD Daily Gridded Rainfall (0.25°×0.25°)
[12:40:14]   spatial_resolution: 0.25° × 0.25° (~28 km × 28 km at equator)
[12:40:14]   coordinate_system: Geographic (WGS-84 / GCS_WGS_1984)
[12:40:14]   lat_range: 6.5°N – 38.5°N
[12:40:14]   lon_range: 66.5°E – 100.5°E
[12:40:14]   grid_points_lat: 129
[12:40:14]   grid_points_lon: 137
[12:40:14]   temporal_coverage: 1901–present (operational product)
[12:40:14]   daily_data_period: 1901–2023 (Pai et al. updated product)
[12:40:14]   file_format: Binary (.grd) or NetCDF-4 depending on download version
[12:40:14]   units: mm/day
[12:40:14]   missing_value_code: -999.0
[12:40:14]   accumulation_period: Previous day 08:30 IST to current day 08:30 IST
[12:40:14]   date_convention: Date label = END of accumulation window (08:30 IST day D)
[12:40:14]   example: File labelled 2010-08-15 covers rainfall 08:30 IST 2010-08-14 to 08:30 IST 2010-08-15
[12:40:14]   source_url: https://www.imdpune.gov.in/Clim_Pred_LRF_New/Grided_Data_Download.html
[12:40:14]   reference: Pai et al. (2014) MAUSAM 65(1), 1-18
[12:40:14] 
── Mahanadi basin IMD grid coverage ──
[12:40:14]   Approximate basin bounding box: {'lat_min': 18.0, 'lat_max': 23.5, 'lon_min': 80.5, 'lon_max': 86.0}
[12:40:14]   Grid cells in bounding box (0.25° resolution): 529
[12:40:14]   Note: Basin polygon clip would reduce this by ~30-40% (non-rectangular basin)
[12:40:14]   Approximate cells within basin polygon: ~343
[12:40:14] 
── Prediction Cutoff Definition ──
[12:40:14]   prediction_time: 08:30 IST on day D (prediction day)
[12:40:14]   target: Flood onset on day D+1 (next calendar day)
[12:40:14]   features_available_at_cutoff:
[12:40:14]     - IMD rainfall for day D (labelled day D, 08:30 IST day D-1 to 08:30 IST day D)
[12:40:14]     - IMD rainfall for day D-1, D-2, ..., D-N (antecedent)
[12:40:14]     - CWC water level at 08:30 IST day D (most recent reading at cutoff)
[12:40:14]     - CWC water level for D-1, D-2, ... (antecedent)
[12:40:14]     - River level change: level(D) - level(D-1)
[12:40:14]   features_NOT_available:
[12:40:14]     - IMD rainfall for day D+1 (not yet accumulated at 08:30 IST day D)
[12:40:14]     - CWC water level after 08:30 IST day D
[12:40:14]     - Any forecast or NWP output (not in scope for baseline model)
[12:40:14]   leakage_risk: HIGH if IMD date label is misread as the start date
[12:40:14]   safe_rule: Feature for day D = IMD file labelled day D (08:30 IST endpoint)
[12:40:14] 
── IMD Missing Value Handling ──
[12:40:14]   missing_code: -999.0
[12:40:14]   typical_missing_rate: < 2% for 1950–2023 period in mainland India
[12:40:14]   handling_protocol: Flag as NaN; do NOT interpolate without documentation
[12:40:14]   spatial_fallback: Use inverse-distance weighted average of adjacent valid cells
[12:40:14]   temporal_rule: If >1 missing day in a 5-day antecedent window, mark sample as INCOMPLETE
[12:40:14]   monsoon_missing: Monsoon season (Jun-Oct) missing rates typically <1% in Mahanadi region
[12:40:14] 
── Download Status ──
[12:40:14]   STATUS: NOT DOWNLOADED — no network access in sandbox
[12:40:14]   Required: IMD 0.25° daily gridded data for Mahanadi catchment, 1998–2022
[12:40:14]   Acquisition path:
[12:40:14]     1. Register at https://www.imdpune.gov.in
[12:40:14]     2. Request: 'Gridded Rainfall Data (0.25° daily)' for years 1998–2022
[12:40:14]     3. OR use IMD Open Data Portal API (OpenData.India.gov.in)
[12:40:14]     4. Alternative: APHRODITE dataset (open-access, but coarser at 0.5°)
```

---

*Report generated by `src/03_rainfall_alignment.py` — DisasterNet AI Milestone 2A*
