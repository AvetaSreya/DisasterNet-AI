# Milestone 2D — Validation Feasibility Assessment
**Date:** 2026-11-23 | **Task 6**
**Target:** Next-day river water-level regression
**Status:** Feasibility assessment only. No model training.

---

## 1. Available Data Summary (Post-Quality-Audit)

**Usable station files for regression** (CONFIRMED or PROBABLE match; no systemic data quality failure):

| Station | Gauge | Match | Season pairs | Flood seasons | Basins |
|---------|-------|-------|-------------|---------------|--------|
| Anandpur 1991-2020 | 739 | PROBABLE | **647** | 3 (2014,2019,2020) | Baitarani |
| Anandpur 2021-2025 | 739 | PROBABLE | **1,014** | 5 (2021–2025) | Baitarani |
| Jamsholaghat | 727 | CONFIRMED | **399** | 2 (2014,2019) | Subarnarekha |
| Jenapur | 759 | PROBABLE | **647** | 3 (2014,2019,2020) | Brahmani |
| Jamshedpur | 308 | CONFIRMED | **649** | 3 (2014,2019,2020) | Subarnarekha |
| Akhuapada | 694 | PROBABLE | **72** | 1 (2014) | Baitarani |
| Rajghat | 731 | CONFIRMED | **70** | 1 (2014) | Subarnarekha |
| **Total** | | | **~3,498** | | 3 basins |

Excluded from regression: Govindpur (UNRESOLVED), Adityapur 1991-2020 (REJECTED + WL anomalies), Adityapur 2021-2025 (REJECTED + systemic failure).

> [!NOTE] All zero WL readings must be excluded from pair construction before computing valid pairs. The 647/649 counts above assume zero-WL days are excluded from both input and target. Actual valid pairs after zero exclusion need re-verification at dataset-build time.

---

## 2. Validation Approaches

### 2.1 Chronological Holdout

**Approach:** Train on data from 2014–2018 (or 2014–2017), test on 2019–2020.

| Station | Training pairs (2014–2018) | Test pairs (2019–2020) | Flood seasons in test |
|---------|--------------------------|----------------------|----------------------|
| Anandpur | ~20–25% of 647 | ~75% of 647 | 2019, 2020 |
| Jamsholaghat | ~106 (2014 season only) | ~293 (2019 season) | 2019 |
| Jenapur | ~20–25% of 673 | ~75% | 2019, 2020 |
| Jamshedpur | ~20–25% of 674 | ~75% | 2019, 2020 |
| Akhuapada | 72 (all 2014) | 0 | None |
| Rajghat | 70 (all 2014) | 0 | None |

**Feasibility: ✅ Yes** for 4 main stations (Anandpur, Jamsholaghat, Jenapur, Jamshedpur).
Akhuapada and Rajghat (2014 only) must be in the training set — they cannot contribute test observations.

**Temporal leakage risk:** None if split is strictly chronological and all features use only D-day data.

**Limitation:** The 2014 training window for Jamsholaghat is a single monsoon season (~106 pairs). The 2019 test season at Jamsholaghat covers a different hydrological regime. Results may show high inter-season variability.

---

### 2.2 Rolling-Origin Evaluation

**Approach:** Train on first N days, predict day N+1. Advance origin by one day. Repeat for all valid pairs.

**Feasibility: ✅ Yes**, in principle. The discontinuous observation windows (many multi-day gaps) mean the rolling window must skip across gaps. Each consecutive observation sequence provides an independent rolling window. The 23 sequences in Anandpur 1991-2020 (longest: 106 days, median: 21 days) can each serve as mini rolling evaluations.

**Practical note:** Rolling origin requires at minimum a few days of "burn-in" history. For lag-3 features, the first 3 days of each sequence are excluded, reducing effective pairs slightly.

**Temporal leakage risk:** None if the rolling cutoff is strictly enforced per sequence.

---

### 2.3 Station-Held-Out Evaluation

**Approach:** Train on all data from N-1 stations, test on the held-out station. Assess generalization to an unseen station.

| Hold-out | Training stations | Training pairs | Test pairs | Basin tested |
|----------|-----------------|---------------|------------|-------------|
| Anandpur | Jamsholaghat + Jenapur + Jamshedpur + Rajghat + Akhuapada | ~1,837 | ~1,661 | Baitarani |
| Jenapur | Anandpur + Jamsholaghat + Jamshedpur + Rajghat + Akhuapada | ~1,840 | ~647 | Brahmani |
| Jamsholaghat | Anandpur + Jenapur + Jamshedpur + Rajghat + Akhuapada | ~1,839 | ~399 | Subarnarekha |
| Jamshedpur | Anandpur + Jamsholaghat + Jenapur + Rajghat + Akhuapada | ~1,837 | ~649 | Subarnarekha |

**Feasibility: ✅ Yes** — all four main stations have sufficient pairs to serve as a held-out test set.

**Station leakage risk:** Jamsholaghat and Jamshedpur are on the same river (Subarnarekha). When one is held out and the other is in training, the model learns Subarnarekha dynamics — this may inflate performance on the held-out Subarnarekha station (data leakage through basin similarity). Use basin-held-out instead for a truly conservative test.

---

### 2.4 Basin-Held-Out Evaluation

**Approach:** Train on stations from 2 basins, test on the held-out basin.

| Hold-out basin | Test stations | Test pairs | Training basins | Training pairs |
|---------------|--------------|------------|----------------|---------------|
| Brahmani | Jenapur | ~647 | Subarnarekha + Baitarani | ~1,837 |
| Baitarani | Anandpur + Akhuapada | ~719 | Subarnarekha + Brahmani | ~1,765 |
| Subarnarekha | Jamsholaghat + Jamshedpur + Rajghat | ~1,118 | Brahmani + Baitarani | ~1,366 |

**Feasibility: ✅ Yes** — all 3 basins have enough data for meaningful held-out evaluation.

**Basin leakage risk:** Low. The three basins are geographically separated and flow independently to the Bay of Bengal. Flood timing and magnitude are driven by different sub-catchments.

**Geographic generalization note:** All 7 usable stations are in a 300 km radius of eastern India (Odisha/Jharkhand). Basin-held-out tests within this region assess intra-regional generalization, not global generalization.

---

## 3. Data Gaps and Leakage Risks

| Risk | Assessment |
|------|-----------|
| Feature leakage (D+1 data in D inputs) | None — daily max/mean/last of D uses only observations ≤ 23:30 IST on D |
| Zero WL as genuine low-water | CAUTION — zeros in Anandpur/Jamshedpur are likely sensor codes, not measurements |
| Anandpur 2021-2025 spike (944.51 m) | Must be excluded from daily max computation for 2025-05-17 |
| Cross-sequence autocorrelation | Within each continuous sequence, autocorrelation is expected and physically real. Splits must respect sequence boundaries (no training on days N-1, N+1 when N is in test set across a gap boundary) |
| Anandpur 2021-2025 excluded from matched events | INDOFLOODS event record ends 2020-05-27; all 2021-2025 observations are outside INDOFLOODS coverage — cannot label positives, but can be used as regression inputs |

---

## 4. Recommended Regression Metrics

### 4.1 MAE (Mean Absolute Error)
- **Unit:** metres
- **Recommended:** ✅ Primary metric. Easy to interpret: "predicted level is X metres off on average."
- **Specifically useful during high-water:** Report MAE separately for days when input WL > warning level.

### 4.2 RMSE (Root Mean Squared Error)
- **Recommended:** ✅ Secondary metric. Penalises large errors more than MAE — appropriate because large prediction errors during floods are more consequential.
- **Limitation:** Sensitive to outliers; will be inflated if zero-WL days are accidentally included.

### 4.3 R² (Coefficient of Determination)
- **Recommended:** ✅ For reporting overall fit. R² near 1.0 expected for WL regression due to persistence autocorrelation — do not use R² alone to claim model performance.
- **Limitation:** High R² is trivially achievable by a persistence model for smooth time series.

### 4.4 NSE (Nash–Sutcliffe Efficiency)
- **Formula:** NSE = 1 − (Σ(obs − pred)² / Σ(obs − mean_obs)²)
- **Recommended:** ✅ **Yes, NSE is appropriate here.** NSE is the standard metric in hydrological model evaluation and directly quantifies improvement over the mean-flow baseline. NSE > 0.5 is typically considered satisfactory; NSE > 0.75 is good; NSE < 0 means the model is worse than predicting the mean.
- **Limitation:** NSE is sensitive to the reference mean — if computed on a multi-station pooled dataset, the mean level differs across stations (datum differences). NSE should be computed **per station separately**, then reported per-station and as a macro-average.

### 4.5 High-Water Error
- **Definition:** MAE and RMSE computed only on days when D water level exceeds the warning threshold.
- **Recommended:** ✅ Essential for flood-relevance assessment. High-water periods are rare (14–15 days at Anandpur, 4 days at Jamsholaghat, 4 days at Jenapur) — standard metrics are dominated by low-flow periods.
- **Limitation:** Very small high-water sample sizes (4–15 days); results will have high variance.

---

## 5. Persistence Baseline

**Definition:** Predicted D+1 level = last valid WL reading on D.

This is the simplest possible baseline and is physically well-motivated (rivers have strong level autocorrelation). Any learned regression model must outperform this baseline to demonstrate added value.

**Persistence error characteristics:**
- Near-zero error during stable low-flow periods (most observation days).
- Large errors during rapid flood rise/fall (which are exactly the hydrologically critical periods).
- Expected baseline RMSE: approximately equal to the daily WL change magnitude.

**Computing the baseline does not require training a model** — it can be evaluated directly on the pair dataset as a data preprocessing step. This should be the first evaluation performed when dataset construction is approved.

---

## 6. Minimum Pairs Planning Criterion

| Station | Pairs | Adequate for chronological split? | Adequate for station-held-out test? |
|---------|-------|---------------------------------|-------------------------------------|
| Anandpur 1991-2020 | 647 | ✅ | ✅ |
| Anandpur 2021-2025 | 1,014 | ✅ | ✅ |
| Jamsholaghat | 399 | ✅ | ✅ |
| Jenapur | 647 | ✅ | ✅ |
| Jamshedpur | 649 | ✅ | ✅ |
| Akhuapada | 72 | ⚠️ Training only (single season) | ⚠️ Limited (small test set) |
| Rajghat | 70 | ⚠️ Training only (single season) | ⚠️ Limited (small test set) |

**Conclusion:** Validation is feasible. The 5 primary stations each have ≥ 399 pairs spanning ≥ 2 flood seasons. Akhuapada and Rajghat are useful as held-out test cases for a single-season evaluation despite their small size.
