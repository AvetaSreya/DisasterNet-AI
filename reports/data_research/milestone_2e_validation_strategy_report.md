# Milestone 2E — Chronological Validation Strategy Report

## 1. The Validation Problem

The finalized Milestone 2D.1 regression dataset (`2,857` primary pairs across 4 stations) contains a **~1,588-day systemwide CWC CKAN gap** between September 2014 and January 2019, plus uneven post-2020 coverage (only Anandpur continues through `2025-05-23`, while Jamsholaghat ends `2020-03-16`).

## 2. Comparison of Five Evaluation Designs

Quantitative metrics from [`milestone_2e_validation_strategy_comparison.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/data_research/milestone_2e_validation_strategy_comparison.csv):

| Strategy | Stations | Train / Val / Test Pairs | Train Monsoon Seasons | Train / Test High-Water Pairs | Longest Seq (days) | Leakage Control & Assessment |
|---|---:|---|---:|---:|---:|---|
| **A. Strict Chronological (`2014–18 / 2019 / 2020`)** | 4 | 268 / 987 / 827 | 1 | 3 / 14 | 82 | **Severe underfitting risk:** Train is 100% 2014 monsoon (80 days), with only 3 high-water pairs. |
| **B. Station-Specific 60/20/20** | 4 | 1,712 / 559 / 562 | 5 | 15 / 14 | 82 | **Cross-station temporal leakage** if pooled (Anandpur 2020–2021 train overlaps 2020 test of other stations). |
| **C. Rolling-Origin Expanding Window (`2014–2020`)** | 4 | 1,712 / 382 / 373 *(final fold)* | 3 | 15 / 10 | 82 | **Most defensible multi-station design:** 3-day embargo per fold; zero target-date overlap; uses 2019+2020H1 before testing 2020 monsoon. |
| **D. Leave-One-Station-Out (LOSO, Jenapur holdout)** | 4 | 1,528 / 0 / 566 | 3 | 20 / 5 | 82 | **Diagnostic only:** Same-date regional storms violate independence; does not test unseen basins when basins overlap. |
| **E. Exploratory Anandpur (`2014–2025`)** | 1 | 719 / 331 / 275 | 4 | 13 / 7 | 67 | **Best single-station longitudinal benchmark** (Train 2014–21, Val 2022–23, Test 2024–25, 3-day embargoes). |

## 3. Recommended Validation Protocol

1. **Primary Multi-Station Protocol:** **Strategy C (Rolling-Origin Expanding Window)** over `2014–2020` with a strict **3-day boundary embargo** at every fold cutoff and **Warning-Exceedance normalization** (`target_D1_exceedance`).
2. **Secondary Single-Station Benchmark:** **Strategy E (Anandpur `2014–2025`)** reported separately to evaluate multi-year monsoon generalization without cross-station confounding.
3. **Prohibited:** Random train/test splits, unembargoed lag windows, and pooling `2021–2025` Anandpur into `Train` while testing `2020` on other stations.
