# Milestone 2H — Chronological Fold Design

## 1. Primary Multi-Station Protocol: Milestone 2E Strategy C (Rolling-Origin Expanding Window)

Evaluated on the 4 primary stations (`Anandpur`, `Jamsholaghat`, `Jenapur`, `Jamshedpur`) over `2014–2020`, with a **3-day boundary embargo** (first 3 calendar days after `train_end` excluded so `D-1..D-3` water-level lags never cross the split boundary):

- **Fold 1:** Train `<= 2019-08-31` | Test `2019-09-04` to `2019-12-31`
- **Fold 2:** Train `<= 2019-12-31` | Test `2020-01-04` to `2020-06-30`
- **Fold 3:** Train `<= 2020-06-30` | Test `2020-07-04` to `2020-12-31` *(Note: Jamsholaghat has 0 pairs in Fold 3 because its record ends 2020-03-16)*

## 2. Exploratory Single-Station Protocol: Milestone 2E Strategy E (Anandpur 2014–2025)

- **Validation Split:** Train `<= 2021-12-31` (`719` pairs) | Test `2022-01-04` to `2023-12-31` (`331` pairs)
- **Test Split (Expanding Origin):** Train `<= 2023-12-31` (`1,053` pairs) | Test `2024-01-04` to `2025-12-31` (`275` pairs)

Full per-station sample counts are saved in [`milestone_2h_fold_feasibility.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/milestone_2h/milestone_2h_fold_feasibility.csv).
