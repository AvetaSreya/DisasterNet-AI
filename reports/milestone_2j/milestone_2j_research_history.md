# Milestone 2J — Complete Research History (Milestones 2A–2I)

## 1. Milestones 2A–2C: Flood-Onset Classification Feasibility

- **Initial Scope:** Daily next-calendar-day flood-onset classification for the **Mahanadi Basin** using INDOFLOODS flood events (`4,548` events across `155` open gauges; `214` metadata gauges) and Central Water Commission (CWC) water-level observations.
- **Geographical & Basin Verification:** Probing the CWC NWDP CKAN API (`nwdp.nwic.gov.in`, 58 WL resources) revealed **zero Mahanadi main-stem WL resources** (the 6 candidate Mahanadi main-stem gauges — Basantpur, Tikerpara, Kantamal, Hirakud Dam, Kesinga, Salebhata — require manual India-WRIS portal downloads). Within INDOFLOODS, only **1 confirmed Mahanadi gauge** existed: **Naraj (`INDOFLOODS-gauge-734`)**, with **1 flood event (`2018-07-23`)**.
- **Ten CWC Files Acquired (Brahmani–Baitarani, Subarnarekha, Burhabalang):** Across `10` downloaded CWC hourly telemetry CSVs (all starting `2014-06-16`, sharing a `~1,588-day` gap from Sep 2014 to Jan 2019), initial matching reported `6` valid onset positives across Anandpur (`3`), Jamsholaghat (`1`), Govindpur (`1`), and Jenapur (`1`).
- **Milestone 2C.1 Audit:** Station-identity auditing revealed that **Govindpur** (`gauge-707`, Burhabalang vs Subernarekha) had an unresolved identity and **Adityapur** (`2021–2025`: `9,768` jumps `> 5 m`; `1991–2020`: `624.0 m` spike) was unusable. With only **5 confirmed onset positives** (1 pending) and `1,865` defensible negatives, chronological classification validation was **infeasible** (`NO-GO` for model training).
- **Status of Classification Objective:** **Preserved as a separate research objective — NOT completed.**

## 2. Milestone 2D & 2D.1: Water-Level Regression Feasibility & Finalization

- **Pivot to Research-Grade Stage Regression:** Investigated predicting next-calendar-day maximum water level (`target_D1_max_wl`) from day-`D` observations.
- **Station Inclusion:** **4 Primary Stations** — Anandpur (`gauge-739`, 2 contiguous files merged with `0` overlap, `0.00 m` coord diff), Jamsholaghat (`gauge-727`), Jenapur (`gauge-759`), Jamshedpur (`gauge-308`); **2 Limited Stations** (`2014` only) — Akhuapada (`gauge-694`), Rajghat (`gauge-731`); **Excluded** — Govindpur and both Adityapur files.
- **Quality Control & Daily Aggregation:** Four non-destructive QC rules (`QC_NAN_WL`, `QC_ZERO_OR_NEGATIVE_WL`, `QC_DATUM_SHIFT_LOW`, `QC_GROSS_SPIKE`) logged **953 observation exclusions** (including a systemwide `2019-09-09` to `2019-09-19` relative-datum outage and Anandpur spikes `80.50 m` / `944.51 m`) and **3 file exclusions**. Using primary coverage policy `ge_12_obs` (`≥12` hourly readings/day), **3,669** QC-valid daily records (`3,264` passing `ge_12_obs`) yielded **2,991** consecutive `(D, D+1)` regression pairs (**2,857 primary**, **134 limited**).
- **Normalization & Persistence Baseline:** Recommended **Warning-Exceedance Anomaly** (`WL - warning_level_m`) because pooled raw-WL `NSE = 0.9997` is inflated by `~100 m` gauge-datum differences. Pooled primary exceedance persistence achieved `MAE = 0.1413 m`, `RMSE = 0.5700 m`, `NSE = 0.8843` overall, but degraded to **`MAE = 3.2118 m`, `RMSE = 4.0451 m`** on the `22` high-water pairs (`D_max_wl > warning_level_m`).
- **Chronological Split Reality:** Fixed `2014–2018 / 2019 / 2020` left only `268` training pairs (single 80-day 2014 monsoon window).

## 3. Milestones 2E–2F: Rainfall Feasibility & Controlled Acquisition

- **IMD Audit & Publication Timing (2E):** Verified `2020.grd` (`25,495,560` bytes, `0.25°`, `129 × 135`, `mm/day`, `-999.0` missing code). Confirmed via **Pai et al. (2014)** that IMD daily rainfall for date `D` accumulates `08:30 IST D-1` to `08:30 IST D`. Because IMD Pune historical archives lack daily publication timestamps and real-time feeds lack a documented daily SLA, `Rainfall D` was excluded and lags ending at `D-1` were designated as **conservative research approximations**.
- **Validation Design (2E):** Selected **Strategy C** (Rolling-Origin Expanding Window over `2014–2020`, `3-day` embargo) and **Strategy E** (Anandpur exploratory `2014–2025`).
- **Acquisition (2F):** Acquired `2014`, `2019`, `2021`, `2022`, `2023`, `2024`, `2025` from official IMD Pune (`imdpune.gov.in`) via `imdlib v0.4.0`. All **8/8** `.grd` files passed integrity checks (`2,991 / 2,991` or `100.0%` coverage for `D-1..D-7`).

## 4. Milestone 2G: Catchment-Weighted Rainfall Feature Engineering

- Projected all 6 valid INDOFLOODS catchment polygons (`8,571.9–35,952.2 km²`, `22–77` cells) into **`EPSG:6933`** (`100.0%` valid land-cell area across all `17,532` station-days).
- Constructed 9 conservative `D-1`-ending features (`rainfall_lag_1`, `lag_2`, `lag_3`, `lag_7`, `sum_3d`, `sum_7d`, `mean_3d`, `mean_7d`, `max_7d`) and joined 1-to-1 into [`milestone_2g_regression_pairs_with_rainfall.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/data/processed/milestone_2g_regression_pairs_with_rainfall.csv) (`2,991` rows, `40` columns; `8/8` integrity checks `PASS`).

## 5. Milestone 2H: Controlled Baseline Regression Experiments

- Evaluated **Persistence**, **Ridge (`alpha=10.0`)**, and **Random Forest (`200` trees, `max_depth=8`)** across `Strategy C` (Folds 1–3) and `Strategy E` using `NO_RAIN` and `WITH_RAIN_COMPACT`.
- **Findings:** Neither Ridge nor RF beat Persistence on overall `ALL`-day MAE (`SS_MAE` `-0.0765` to `-0.8482` in Strategy C) due to baseflow mean-reversion under L2 loss, though RF beat Persistence on overall RMSE/NSE in all 3 Strategy C folds (`0.4006–0.7244 m` vs `0.5090–0.7992 m`) and on the small high-water subsets (`n = 14` Strategy C, `n = 4` Strategy E).

## 6. Milestone 2I: Residual & MAE-Oriented Regression & Warning Exceedance

- **Residual Target (`delta_WL = target_D1_max_wl - D_max_wl`) + MAE-Oriented RF (`criterion='absolute_error'`):**
  - `Residual_RF_MAE` beat Persistence on overall MAE in `Fold 1` (`0.2059` vs `0.2071 m`, `SS_MAE +0.0060`), `Fold 2` (`0.0620` vs `0.0671 m`, `+0.0757`), and `Strategy E Test 2024–2025` (`0.2516` vs `0.2748 m`, `+0.0846`), **but failed** in monsoon-heavy `Fold 3` (`0.2610` vs `0.2519 m`, `-0.0362`) due to `Jenapur` (`SS_MAE -0.5094`), despite positive skill at `Anandpur` (`+0.0705`) and `Jamshedpur` (`+0.0285`).
  - **Rainfall Ablation:** Weak/mixed in pooled Strategy C (`±0.003` `SS_MAE`); modestly positive in `Strategy E` (`Anandpur`).
  - **Separate D1 vs D2:** On **D2 Next-Day Warning Exceedance** (`target_D1_max_wl > warning_level_m`, only `12` positives in Strategy C), **Persistence (`Recall = 0.7143, F1 = 0.6667` in Fold 3) outperformed all residual ML models (`Recall = 0.1429–0.2857`)**.
- **Conclusions:** `CONDITIONAL GO` for targeted research (`Residual_RF_MAE`), **`NO-GO` for D2 warning alerting**, and **`NO-GO` for operational forecasting**.
