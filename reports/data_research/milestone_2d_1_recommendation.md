# Milestone 2D.1 — Final Recommendation: Regression Dataset Finalization & Persistence Baseline

## 1. Executive Summary

- **Dataset Status:** **FINALIZED (10/10 integrity checks PASS)** for research-grade next-day maximum river water-level regression (`target_D1_max_wl`).
- **Model Training Status:** **NO MODEL TRAINING EXECUTED** (per Milestone 2D.1 scope). Next-step model training requires (1) joining IMD gridded rainfall features and (2) explicit user approval.
- **Target Scope:** **Research target only — not an operational forecast**, because CWC real-time telemetry publication latency remains unknown.
- **Original Objective Preserved:** Next-calendar-day flood-onset classification remains documented as a separate research objective and is not replaced or removed.

## 2. Synthesis of Key Findings (Tasks A–I)

1. **Station Inclusion (Task A):**
   - **4 Primary Stations:** Anandpur (gauge-739, merged across 2 contiguous files with 0 overlap and 0.00 m coordinate difference; 1,789 raw obs days), Jamsholaghat (gauge-727; 418 obs days), Jenapur (gauge-759; 673 obs days), Jamshedpur (gauge-308; 674 obs days).
   - **2 Limited Stations:** Akhuapada (gauge-694; 78 obs days, 2014 only) and Rajghat (gauge-731; 77 obs days, 2014 only).
   - **3 Excluded Files:** Govindpur (unresolved Burhabalang vs Subernarekha identity), Adityapur 1991–2020 (rejected identity, 624.0 m spike), and Adityapur 2021–2025 (systemic telemetry failure, 9,768 jumps > 5 m).
2. **Observation Quality Control (Task B):**
   - Four non-destructive QC rules (`QC_NAN_WL`, `QC_ZERO_OR_NEGATIVE_WL`, `QC_DATUM_SHIFT_LOW`, `QC_GROSS_SPIKE`) logged **953 observation exclusions** and **3 file exclusions** in `milestone_2d_1_anomaly_exclusion_log.csv`.
   - Caught a **systemwide 2019-09-09 to 2019-09-19 relative-datum outage** across all 4 primary stations plus two gross spikes at Anandpur (`80.50 m` on 2025-05-06 and `944.51 m` on 2025-05-17).
3. **Aggregation Coverage Policy (Task C & D):**
   - Selected **`ge_12_obs` (≥ 12 valid hourly readings/day)** as primary policy (82.97%–96.08% retention on primary stations) and `ge_1_obs` as sensitivity policy.
   - Generated **3,669 QC-valid daily records** (`3,264` passing `ge_12_obs`) in `data/processed/milestone_2d_1_daily_max_water_level.csv`.
4. **Regression Pairs & Normalization (Task E & F):**
   - Constructed **2,991 strictly consecutive `(D, D+1)` pairs** (**2,857 primary**, **134 limited**) in `data/processed/milestone_2d_1_regression_pairs.csv`, with within-station lags (`D-1`, `D-2`, `D-3`) and day-over-day changes.
   - Recommended **Warning-Exceedance Anomaly (`WL - warning_level_m`)** for pooled multi-station modeling so between-station datum offsets (18.9 m–115.8 m) do not artificially inflate pooled $R^2$ / NSE.
5. **Persistence Baseline (Task G):**
   - Pooled primary exceedance persistence achieves `MAE = 0.1413 m`, `RMSE = 0.5700 m`, `NSE = 0.8843` overall, **but fails severely during high-water conditions** (`n = 22` pairs: `MAE = 3.2118 m`, `RMSE = 4.0451 m`; Anandpur high-water `MAE = 3.8693 m`).
   - Any candidate ML model must demonstrate meaningful skill improvement over persistence specifically on **high-water / monsoon subsets**.
6. **Chronological Split & Integrity (Task H & I):**
   - Because of the ~1,588-day CWC gap (Sep 2014–Jan 2019), a fixed `2014–2018` Train / `2019` Val / `2020` Test split leaves only **268 primary training pairs** (all from a single 80-day 2014 monsoon window, with only 3 high-water pairs).
   - A **3-day boundary embargo** is required at `2019-12-31 / 2020-01-01` (and `2020-12-31 / 2021-01-01` for Anandpur) to prevent cross-split lag leakage.
   - All **10/10 integrity checks** passed on the final pair dataset.

## 3. Recommended Next Step (Pending User Approval)

**CONDITIONAL GO for feature completion, NO-GO for immediate training:**
1. Join **IMD gridded rainfall** (antecedent 1-day, 3-day, 7-day catchment rainfall) to `milestone_2d_1_regression_pairs.csv` so the model has meteorological forcing rather than autoregressive stage alone.
2. Evaluate an **expanding-window chronological scheme** for Anandpur (which has 1,328 pairs through 2025) alongside the multi-station 2014/2019/2020 split.
3. Request explicit user approval before training any baseline regression models.
