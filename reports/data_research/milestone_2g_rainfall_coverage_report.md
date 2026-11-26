# Milestone 2G — Daily Catchment-Weighted Rainfall Coverage Report

## 1. Methodology & Minimum Coverage Threshold

For each of the 6 included stations and all `2,922` calendar days across the 8 verified IMD years (`2014`, `2019–2025`), catchment-area-weighted daily rainfall (`catchment_rain_mm`) was computed using `EPSG:6933` intersection-area weights:

$$R_{\text{catch}}(d) = \frac{\sum_{i \in \text{valid}(d)} w_i R_i(d)}{\sum_{i \in \text{valid}(d)} w_i}$$

- Missing (`-999.0` / `NaN`) grid cells are excluded without zero-filling or interpolation.
- **Primary Minimum Coverage Threshold:** **`95.0%`** of total catchment area (`valid_area_pct >= 95.0`).
- **Sensitivity Thresholds Recorded:** `80.0%`, `90.0%`, and `95.0%` (`pass_80pct`, `pass_90pct`, `pass_95pct`).

## 2. Coverage Results (`17,532` Station-Days)

Saved in [`milestone_2g_daily_catchment_rainfall.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/data/processed/milestone_2g_daily_catchment_rainfall.csv):

| Station | Total Days (8 Years) | Min Valid Area (%) | Days Passing 80% | Days Passing 90% | Days Passing 95% | Missing `catchment_rain_mm` |
|---|---:|---:|---:|---:|---:|---:|
| **Anandpur** | 2,922 | 100.0% | 2,922 | 2,922 | 2,922 | 0 |
| **Jamsholaghat** | 2,922 | 100.0% | 2,922 | 2,922 | 2,922 | 0 |
| **Jenapur** | 2,922 | 100.0% | 2,922 | 2,922 | 2,922 | 0 |
| **Jamshedpur** | 2,922 | 100.0% | 2,922 | 2,922 | 2,922 | 0 |
| **Akhuapada** | 2,922 | 100.0% | 2,922 | 2,922 | 2,922 | 0 |
| **Rajghat** | 2,922 | 100.0% | 2,922 | 2,922 | 2,922 | 0 |

Every intersecting land cell in all 6 catchments has 100.0% valid data across all 2,922 days; therefore, `80%`, `90%`, and `95%` thresholds yield identical **100.0% coverage**.
