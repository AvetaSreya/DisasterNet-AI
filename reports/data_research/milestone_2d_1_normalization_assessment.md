# Milestone 2D.1 — Water-Level Normalization Assessment

## 1. Motivation

Across the 6 included stations, gauge-datum elevations span more than an order of magnitude:
- **Rajghat:** median 6.37 m (warning 9.45 m, danger 10.36 m)
- **Akhuapada:** median 16.95 m (warning 17.83 m, danger 17.83 m)
- **Jenapur:** median 18.91 m (warning 22.00 m, danger 23.00 m)
- **Anandpur:** median 33.80 m (warning 37.44 m, danger 38.36 m)
- **Jamsholaghat:** median 43.84 m (warning 48.32 m, danger 49.16 m)
- **Jamshedpur:** median 115.41 m (warning 122.50 m, danger 123.50 m)

If raw water level (`WL` in metres) is pooled across stations without datum centering, between-station datum offsets (~100 m) dominate variance and artificially inflate pooled $R^2$ / NSE.

## 2. Comparison of Normalization Strategies

| Strategy | Formula | Physical Interpretability | Leakage Risk | Limitations |
|---|---|---|---|---|
| **Raw WL (m)** | $WL$ | Direct stage in metres above gauge datum | None | Cannot pool across stations without station-specific datum effects |
| **Exceedance Anomaly (m)** | $WL - WL_{\text{warning}}$ | **High:** metres below/above official CWC warning threshold (0 m = warning) | None (uses static official metadata) | **Akhuapada** has `warning == danger == 17.83 m` (possible metadata error), so exceedance at Akhuapada must be flagged |
| **Danger-Relative Ratio** | $WL / WL_{\text{danger}}$ | Moderate: fraction of danger elevation, but sensitive to arbitrary gauge zero | None | Stations with higher gauge-zero datum (e.g., Jamshedpur 123.5 m) compress variations compared to Rajghat (10.36 m) |
| **Training-Period Z-Score** | $(WL - \mu_{\text{train}, s}) / \sigma_{\text{train}, s}$ | Low: dimensionless standard deviations | **Requires strict fit on train split only** | Cannot be computed until a split is finalized; sensitive to short 2014 training period |

## 3. Recommendation

- **Primary Normalization:** Use **Exceedance Anomaly** (`wl_exceedance_D = D_max_wl - warning_level_m`, `target_D1_exceedance = target_D1_max_wl - warning_level_m`) for any multi-station pooled analysis or cross-station comparison.
- **Preserve Raw WL:** Retain `D_max_wl` and `target_D1_max_wl` (metres) in `milestone_2d_1_regression_pairs.csv` for single-station modeling and human-readable hydrological verification.
- **Akhuapada Caveat:** Do not use Akhuapada exceedance values in pooled primary training without noting the `warning == danger == 17.83 m` metadata anomaly (Akhuapada is already excluded from primary stations due to 2014-only limited coverage).
