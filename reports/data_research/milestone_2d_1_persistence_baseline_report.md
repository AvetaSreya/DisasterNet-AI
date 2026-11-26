# Milestone 2D.1 — Persistence Baseline Report

## 1. Definition

The persistence baseline predicts tomorrow's maximum water level as equal to today's maximum water level:

$$\widehat{WL}_{D+1} = WL_D$$

Metrics are reported in [`milestone_2d_1_persistence_baseline.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/data_research/milestone_2d_1_persistence_baseline.csv) for all 6 stations individually and for the pooled primary stations (both raw WL and warning-exceedance WL), on both the full dataset and the 2020 test period.

## 2. Full-Dataset Persistence Results

| Station / Pool | $N$ Pairs | MAE (m) | RMSE (m) | $R^2$ | NSE | Mean Target (m) | Bias (m) | High-Water Pairs ($WL_D > \text{Warn}$) | High-Water MAE (m) | High-Water RMSE (m) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Anandpur** | 1,328 | 0.1780 | 0.6929 | 0.5604 | 0.4661 | 34.2743 | +0.0199 | 14 | **3.8693** | **4.5906** |
| **Jamsholaghat** | 366 | 0.1468 | 0.6178 | 0.4932 | 0.4065 | 44.1445 | -0.0012 | 4 | **3.5025** | **3.9803** |
| **Jenapur** | 566 | 0.0365 | 0.1858 | 0.8422 | 0.8383 | 18.9686 | +0.0005 | 4 | 0.6200 | 0.6291 |
| **Jamshedpur** | 597 | 0.1554 | 0.4694 | 0.7735 | 0.7574 | 115.7662 | -0.0035 | 0 | — | — |
| **Akhuapada** *(limited)* | 70 | 0.2486 | 0.5019 | 0.7748 | 0.7540 | 17.0537 | -0.0229 | 9 | 1.0389 | 1.2655 |
| **Rajghat** *(limited)* | 64 | 0.5261 | 1.2471 | 0.3546 | 0.1392 | 6.8853 | +0.0561 | 4 | 0.7950 | 1.0384 |
| **Pooled Primary (Raw WL)** | 2,857 | 0.1413 | 0.5700 | 0.9997 | 0.9997 | 49.5351 | +0.0084 | 22 | 3.2118 | 4.0451 |
| **Pooled Primary (Exceedance)** | 2,857 | 0.1413 | 0.5700 | 0.8890 | 0.8843 | -4.0141 | +0.0084 | 22 | 3.2118 | 4.0451 |

## 3. 2020 Test-Period Persistence Results

| Station / Pool | $N$ Pairs | MAE (m) | RMSE (m) | $R^2$ | NSE | High-Water Pairs | High-Water MAE (m) | High-Water RMSE (m) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Anandpur** | 260 | 0.2460 | 0.9553 | 0.2975 | 0.0120 | 5 | 5.0000 | 5.8013 |
| **Jamsholaghat** *(pre-monsoon only)* | 50 | 0.2152 | 1.0760 | 0.0004 | -1.0408 | 1 | 5.3800 | 5.3800 |
| **Jenapur** | 252 | 0.0677 | 0.2482 | 0.8293 | 0.8241 | 4 | 0.6200 | 0.6291 |
| **Jamshedpur** | 277 | 0.1180 | 0.3940 | 0.8423 | 0.8359 | 0 | — | — |
| **Pooled Primary (Exceedance)** | 839 | 0.1483 | 0.6493 | 0.8789 | 0.8739 | 10 | 3.2860 | 4.4588 |

## 4. Key Diagnostic Findings

1. **Datum-Inflation Warning:** Pooled Raw-WL NSE (`0.9997`) is an artifact of between-station datum differences (18.97 m vs 115.77 m). Any pooled model must be evaluated on **Exceedance Anomaly** (`WL - warning_level`) or **per-station NSE**.
2. **Severe High-Water Degradation:** While overall MAE is low (0.04–0.18 m) due to stable baseflow days, persistence errors surge **20×–25×** during high-water conditions (`3.87 m` MAE at Anandpur, `3.50 m` at Jamsholaghat, `3.21 m` pooled). Any future ML model must beat persistence **specifically on high-water / monsoon subsets**, not merely on overall baseflow MAE.
3. **2020 Test Limitations:** Akhuapada and Rajghat have 0 pairs in 2020; Jamsholaghat ends on `2020-03-16` (50 pairs, NSE `-1.0408`).
