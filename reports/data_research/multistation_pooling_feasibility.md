# Multi-Station Pooling Feasibility
## DisasterNet AI — Research-Informed Label Strategy Assessment
**Date:** 2026-11-17 | **Role:** Senior hydrological data engineer and ML research auditor

---

## 1. Available Stations and Their Characteristics

| Station | Gauge | Match | Basin | River | Obs days (1991-2020) | Obs days (2021-2025) | WL range (m) | Warning (m) | Danger (m) |
|---------|-------|-------|-------|-------|---------------------|---------------------|-------------|-------------|-----------|
| Anandpur | 739 | PROBABLE | Brahmani–Baitarni | Baitarani | 673 | 1,116 | 0–43.75 | 37.44 | 38.36 |
| Jamsholaghat | 727 | CONFIRMED | Subarnarekha | Subarnarekha | 418 | — | 0.64–49.66 | 48.32 | 49.16 |
| Jenapur | 759 | PROBABLE | Brahmani–Baitarni | Brahmani | 673 | — | 0.04–23.29 | 22.0 | 23.0 |
| Jamshedpur | 308 | CONFIRMED | Subarnarekha | Subarnarekha | 674 | — | 0–122.22 | 122.5 | 123.5 |
| Akhuapada | 694 | PROBABLE | Brahmani–Baitarni | Baitarani | 78 | — | 15.55–20.62 | 17.83 | 17.83 |
| Rajghat | 731 | CONFIRMED | Subarnarekha | Subarnarekha | 77 | — | 0.76–10.23 | 9.45 | 10.36 |
| Govindpur | 707 | UNRESOLVED | Subernarekha | Burhabalang? | 77 | — | — | — | — |
| Adityapur | — | REJECTED | Subernarekha | Subarnarekha | 487 | 1,365 | — | — | — |

**For pooling purposes: use only CONFIRMED + PROBABLE stations (6 stations, 3 basins).**

---

## 2. Station Identity Confidence Assessment

Pooling requires that each station's observations are attributed to the correct gauge and basin. Identity confidence:

- **CONFIRMED** (Jamsholaghat, Jamshedpur, Rajghat): ≤5 m coordinate difference, identical names, identical river. Safe to pool.
- **PROBABLE** (Anandpur, Jenapur, Akhuapada): ≤1,202 m coordinate difference (Jenapur is the outlier), consistent river and basin names. Acceptable to pool with the Jenapur coordinate discrepancy documented as a limitation.
- **UNRESOLVED** (Govindpur) and **REJECTED** (Adityapur): **must not be pooled** for event labelling. Adityapur observations may be retained as covariate inputs for the Subarnarekha basin if regression is used (no event labels needed), but cannot contribute flood-event-based labels.

---

## 3. Observation Periods

All 6 usable stations have CWC CKAN telemetry starting **2014-06-16**. Period overlap:

- **2014-06-16 → 2014-09-26**: All 6 stations have data (Akhuapada and Rajghat only cover this window).
- **2014-06-16 → 2020-03-18**: Jamsholaghat, Jenapur, Jamshedpur, Anandpur 1991-2020.
- **2014-06-16 → 2020-12-31**: Anandpur 1991-2020, Jenapur, Jamshedpur.
- **2021-01-01 → 2025-12-29**: Anandpur 2021-2025 only (of the matched stations).

**Implication for pooled training:** A pooled model trained across all stations can use the full observation window per station (not just the overlapping window), provided the model uses station identity as a feature and no cross-station leakage is introduced.

---

## 4. Measurement Units and Datum Consistency

All CWC water-level values are in **metres above gauge datum** (station-specific). This is NOT a common horizontal datum — Anandpur at 37 m and Jamshedpur at 122 m are on different gauge datums. Direct pooling of raw water levels would be physically meaningless.

**Three normalization strategies for regression pooling:**

| Strategy | Method | Advantages | Limitations |
|----------|--------|------------|-------------|
| Gauge-relative normalization | WL / danger_level per station | Simple; produces 0–1 range | Assumes danger level is a comparable physical quantity across stations |
| Z-score per station | (WL − μ) / σ per station | Removes station mean and scale | Historical μ/σ depend on training window; leak risk if computed on full dataset |
| Exceedance anomaly | WL − warning_level per station | Directly relevant to alert threshold; comparable flood severity across stations | Requires reliable warning level metadata (confirmed from INDOFLOODS) |

**Recommended:** Gauge-relative normalization (WL / danger_level) or exceedance anomaly (WL − warning_level). Both require the official threshold values, which are available from INDOFLOODS metadata for all 6 stations.

---

## 5. Warning and Danger Threshold Availability

All 6 verified stations have warning and danger levels in INDOFLOODS metadata (`Warning Level`, `Danger Level` columns). Values verified by cross-checking against the observed WL maxima in CWC data:

- **Jamsholaghat**: Observed max 49.66 m vs danger 49.16 m — consistent (1 event exceeded danger).
- **Jenapur**: Observed max 23.29 m vs danger 23.0 m — consistent (1 event slightly exceeded danger).
- **Anandpur**: Observed max 43.75 m vs danger 38.36 m — consistent (some flood events significantly exceeded danger).
- **Jamshedpur**: Observed max 122.22 m vs danger 123.5 m — consistent (level approached but did not exceed danger in CKAN period).
- **Akhuapada, Rajghat**: Short windows; observed max stays below danger.

---

## 6. Spatial and Temporal Leakage Considerations

### Temporal leakage
- For regression: the target is D+1 water level. All features must come from D or earlier. Daily max/mean/last observation on D uses no D+1 data — no leakage.
- For onset classification: the label rule (event starts D+1) already enforces the temporal boundary. The exclusion zone prevents using within-event observations as negatives.
- **Cross-file leakage**: Anandpur 1991-2020 and 2021-2025 share the same physical station. If both files are used in training, the split must be chronological to avoid future data leaking into the training set.

### Spatial leakage
- Jamshedpur and Adityapur are on the same river (Subarnarekha), 5.1 km apart, with Adityapur downstream. If both files are used (Adityapur as negative-only observations), their values will be correlated. The station-held-out validation must exclude both when holding out the Subarnarekha basin.
- Anandpur and Akhuapada are both on the Baitarani river. Holding out one when testing the other creates a spatially-contaminated test if they are upstream/downstream. **Spatial arrangement needs verification** (not yet done from DEM/network analysis).

### Station-held-out validation design
- **Train:** Subarnarekha stations (Jamsholaghat, Jamshedpur) + Baitarani 2021-2025 (Anandpur).
- **Test:** Brahmani station (Jenapur).
- This tests generalization to a different river.

### Basin-held-out validation design
- **Train:** Subarnarekha basin (Jamsholaghat, Jamshedpur, Rajghat — all CKAN files).
- **Test:** Baitarani basin (Anandpur, Akhuapada) + Brahmani (Jenapur).
- Tests cross-basin generalization. With 3 basins and 6 stations this is feasible but limited.

---

## 7. Station-Specific Feature Normalization

For a pooled model, include station identity as a categorical feature (station embedding or one-hot) to allow the model to learn station-specific behaviour. Additional normalized features:

- `wl_exceedance = WL − warning_level` (negative when below warning, positive when above)
- `wl_fraction = WL / danger_level`
- `station_id` (categorical)
- `day_of_year` (cyclical encoding)
- `monsoon_flag` (1 if June–September)

Optionally: antecedent WL (D-1, D-2, D-3) where available.

---

## 8. Does Pooling Automatically Improve Model Quality?

**No.** Pooling increases training sample size but introduces:
1. Station-specific WL dynamics that a single model must learn simultaneously.
2. Potential negative transfer if river responses differ substantially (flash rivers vs. slow rivers).
3. Requirements for careful normalization that itself introduces modelling choices.

Pooling is beneficial when:
- The rivers respond to rainfall similarly (plausible within the Brahmani–Subarnarekha physiographic region of eastern India).
- Sufficient data exists per station for the model to learn station-specific behaviour via identity features.
- It is not beneficial if Jenapur (Brahmani) has fundamentally different flood dynamics from Jamsholaghat (Subarnarekha).

**Practical recommendation:** Train individual station models first (single-station baselines), then pool. Compare station-held-out RMSE for pooled vs single-station. Only adopt pooling if it demonstrably improves held-out performance.

---

## 9. Feasibility Summary

| Validation type | Feasible for regression (C)? | Feasible for onset (A)? |
|----------------|------------------------------|------------------------|
| Chronological split | ✅ Yes (3+ years per station) | ❌ No (< 2 positives per split) |
| Station-held-out | ✅ Yes (6 stations, 3 basins) | ❌ No (≤ 3 stations with positives) |
| Basin-held-out | ✅ Yes (3 basins) | ❌ No |
| Event-grouped CV | N/A | ❌ No (≤ 3 events per station) |
