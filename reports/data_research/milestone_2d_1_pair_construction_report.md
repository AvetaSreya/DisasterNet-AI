# Milestone 2D.1 — Regression Pair Construction Report

## 1. Overview

Next-day regression pairs `(D, D+1)` were constructed from [`milestone_2d_1_daily_max_water_level.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/data/processed/milestone_2d_1_daily_max_water_level.csv) and written to [`milestone_2d_1_regression_pairs.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/data/processed/milestone_2d_1_regression_pairs.csv).

- **Target:** `target_D1_max_wl` (calendar day `D+1` maximum water level, in metres).
- **Strict Consecutiveness:** `D` and `D+1` must be consecutive calendar days (`date_D1 - date_D == 1 day`), and **both** days must pass the primary `ge_12_obs` coverage policy.
- **Station Isolation:** Lags (`D-1`, `D-2`, `D-3`) and day-over-day changes (`D_to_D1_change`, `D1_to_D2_change`) are computed strictly within each station; missing lag days are left as `NaN` rather than dropping the pair.

## 2. Exact Row Counts by Exclusion Step

| Station | Role | QC-Valid Days (`≥1 obs`) | Excluded by `<12 obs` | Passing Days (`≥12 obs`) | Excluded (No Passing `D+1`) | **Final Valid Pairs** | Pairs with Full 3-Day Lags |
|---|---|---:|---:|---:|---:|---:|---:|
| **Anandpur** | Primary | 1,779 | 303 | 1,476 | 148 | **1,328** | 1,037 |
| **Jamshedpur** | Primary | 664 | 33 | 631 | 34 | **597** | 516 |
| **Jamsholaghat** | Primary | 408 | 16 | 392 | 26 | **366** | 306 |
| **Jenapur** | Primary | 663 | 48 | 615 | 49 | **566** | 469 |
| *Subtotal (Primary)* | — | *3,514* | *400* | *3,114* | *257* | ***2,857*** | *2,328* |
| **Akhuapada** | Limited | 78 | 1 | 77 | 7 | **70** | 56 |
| **Rajghat** | Limited | 77 | 4 | 73 | 9 | **64** | 47 |
| **Total (All 6)** | — | **3,669** | **405** | **3,264** | **273** | **2,991** | **2,431** |

## 3. Anandpur File-Boundary Continuity

Anandpur spans two contiguous CWC files (`1991–2020` ending `2020-12-31`, `2021–2025` starting `2021-01-01`) with zero date or timestamp overlap and 0.00 m coordinate difference. Both `2020-12-31` and `2021-01-01` pass `ge_12_obs`, yielding 1 boundary pair (`2020-12-31 -> 2021-01-01`).
