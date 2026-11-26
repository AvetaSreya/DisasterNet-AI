# Milestone 2G — Feature Coverage & Descriptive Quality Report

## 1. Completeness & Threshold Sensitivity (`80%`, `90%`, `95%`)

- **Overall Completeness:** **`2,991 / 2,991` (`100.0%`)** pairs have all 9 candidate catchment-weighted rainfall features complete.
- **Primary Stations:** `2,857 / 2,857` (`100.0%`); **Limited Stations:** `134 / 134` (`100.0%`); **Anandpur Exploratory (`2014–2025`):** `1,328 / 1,328` (`100.0%`).
- **D-1, D-1..D-3, D-1..D-7 Windows:** `2,991 / 2,991` (`100.0%`) complete; `0` incomplete 3-day or 7-day windows.
- **Threshold Sensitivity (`80%`, `90%`, `95%`):** Identical (`2,991 / 2,991` complete at every threshold) because every catchment polygon achieves `100.0%` valid land-cell area across all 8 IMD years.

## 2. Descriptive Comparison: Nearest Grid Cell vs. Catchment-Weighted Rainfall

*(Descriptive comparison only — no model training or predictive claims made.)*

| Station | Pairs | Mean Catchment `lag_1` (mm) | Mean Nearest-Cell `lag_1` (mm) | Corr `lag_1` (Catch vs Near) | Corr `sum_7d` (Catch vs Near) |
|---|---:|---:|---:|---:|---:|
| Anandpur | 1328 | 4.115 | 4.171 | 0.8115 | 0.8812 |
| Jamsholaghat | 366 | 4.772 | 5.694 | 0.7196 | 0.7583 |
| Jenapur | 566 | 5.221 | 6.142 | 0.6452 | 0.8068 |
| Jamshedpur | 597 | 4.559 | 5.258 | 0.7161 | 0.8419 |
| Akhuapada | 70 | 13.811 | 12.819 | 0.7460 | 0.7437 |
| Rajghat | 64 | 10.225 | 13.095 | 0.6734 | 0.8065 |

Full breakdown by station, group, and year is saved in [`milestone_2g_feature_coverage.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/data_research/milestone_2g_feature_coverage.csv).
