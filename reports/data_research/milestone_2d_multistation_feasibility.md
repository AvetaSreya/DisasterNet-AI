# Milestone 2D — Multi-Station Modelling Feasibility
**Date:** 2026-11-23 | **Task 7**
**Status:** Feasibility investigation only. No model training.

---

## 1. Can Observations From Different Stations Be Pooled?

**Short answer: Yes, with mandatory per-station normalization and strict leakage controls.**

Pooling is physically justified because all 7 usable stations are in the same physiographic region
(eastern India — Odisha and Jharkhand), share the same monsoon-driven flood seasonality (June–September),
and respond to the same large-scale atmospheric forcing (Bay of Bengal cyclones, northeast monsoon,
orographic rainfall on the Eastern Ghats). However, they are on different rivers with different catchment
areas, flow regimes and gauge datums — these differences require explicit treatment.

---

## 2. River and Basin Differences

| Basin | Stations | Rivers | Catchment context |
|-------|----------|--------|------------------|
| Subarnarekha | Jamsholaghat, Jamshedpur, Rajghat | Subarnarekha | Fast-responding; originates in Jharkhand plateau; flashier monsoon response |
| Baitarani | Anandpur, Akhuapada | Baitarani | Medium-sized; originates in Keonjhar district, Odisha |
| Brahmani | Jenapur | Brahmani | Large basin; originates in Chhattisgarh; slower, larger catchment |

Pooling across basins tests whether the regression learns generalizable hydraulic behaviour or only station-specific patterns. The Brahmani at Jenapur has a larger catchment than the Subarnarekha at Jamsholaghat — flood timing, magnitude and recession rates differ.

---

## 3. Measurement Units and Datums

**All 7 stations: water level in metres above gauge datum.** The gauge datum is station-specific and
is NOT a shared horizontal reference. Direct comparison of raw WL values is physically meaningless:

- Anandpur WL ≈ 32–44 m (gauge datum ≈ 32 m above some reference)
- Jamshedpur WL ≈ 110–123 m (gauge datum at a higher elevation)
- Jenapur WL ≈ 18–23 m
- Jamsholaghat WL ≈ 42–50 m
- Rajghat WL ≈ 1–10 m

A model trained on raw pooled WL values would need to learn station-specific level distributions, which
is feasible with station identity features but introduces unnecessary complexity.

---

## 4. Station-Specific Normalization Options

Three defensible normalization strategies — evaluated independently:

### A. Exceedance Anomaly (recommended)
`WL_norm = WL − warning_level` per station

| Station | Warning level (m) | Range in normalized units |
|---------|-----------------|--------------------------|
| Anandpur | 37.44 | ≈ −37 to +6 m |
| Jamsholaghat | 48.32 | ≈ −48 to +1 m |
| Jenapur | 22.0 | ≈ −22 to +1 m |
| Jamshedpur | 122.5 | ≈ −123 to 0 m |
| Akhuapada | 17.83 | ≈ −2 to +3 m |
| Rajghat | 9.45 | ≈ −9 to +1 m |

**Advantage:** Directly interpretable — positive values indicate flood conditions; negative values
indicate pre-flood stage. The warning level is a physically defined threshold (official CWC/INDOFLOODS).
**Limitation:** Jamshedpur warning = danger level minus 1 m; most observed levels are very negative
(−10 to 0), indicating the CKAN telemetry captures near-warning conditions only.

### B. Danger-Level Fraction
`WL_norm = WL / danger_level` per station

**Advantage:** Bounded in a physically meaningful range; 1.0 = at danger level.
**Limitation:** Different physical meaning across stations with different danger magnitudes.

### C. Z-Score (per training period)
`WL_norm = (WL − μ_train) / σ_train`

**Advantage:** Standard ML practice; removes station mean and scale.
**Limitation:** Requires careful computation on training data only (no test-set mean leakage). Historical μ varies with season; a model trained on 2014+2019 may have different μ than a model evaluated on 2020.

**Recommendation:** Use **exceedance anomaly (A)** as the primary normalization. Use Z-score (C) for
ablation studies when reporting on pooled model performance.

> [!IMPORTANT] Akhuapada warning level equals danger level (17.83 = 17.83). This likely reflects a metadata entry error or a station where both thresholds are the same. The exceedance anomaly for Akhuapada uses warning = 17.83 m — but interpret caution flag for this station.

---

## 5. Observation Periods and Pooling Windows

| Station | 1991-2020 period | 2021-2025 period | Total pairs |
|---------|-----------------|-----------------|------------|
| Anandpur | 647 (2014,2019,2020) | 1,014 (2021–2025) | 1,661 |
| Jamsholaghat | 399 (2014,2019) | — | 399 |
| Jenapur | 647 (2014,2019,2020) | — | 647 |
| Jamshedpur | 649 (2014,2019,2020) | — | 649 |
| Akhuapada | 72 (2014) | — | 72 |
| Rajghat | 70 (2014) | — | 70 |

For a pooled model training on **all 1991-2020 files**, the pooled training window is 2014–2020 with
most data concentrated in 2014, 2019 and 2020 monsoon seasons (June–September) plus non-monsoon gaps.
Adding Anandpur 2021-2025 extends the pool to 2025 — but only for one station.

The **pooled training set is unbalanced**: Anandpur contributes disproportionately more pairs (1,661 vs 399–649 for others). This should be addressed in the dataset specification with per-station subsampling or sample weighting.

---

## 6. Missingness Comparison

| Station | % Day coverage | Major gap |
|---------|---------------|-----------|
| Anandpur 1991-2020 | 28.1% | 1,588-day gap (2015–2018) |
| Anandpur 2021-2025 | 61.2% | 248-day max gap |
| Jamsholaghat | 19.9% | 1,588-day gap (2015–2018) |
| Jenapur | 28.1% | Same 1,588-day gap |
| Jamshedpur | 28.2% | Same 1,588-day gap |
| Akhuapada | 75.7% | 14-day max gap |
| Rajghat | 74.8% | 14-day max gap |

The 1,588-day gap (≈2015-01-01 to 2019-06-15) affects Anandpur, Jamsholaghat, Jenapur and Jamshedpur simultaneously. This is not a station-specific problem — it reflects a systemwide gap in the CWC CKAN telemetry archive. Any pooled model must treat these as missing (not imputed).

---

## 7. Spatial and Temporal Leakage Controls

### Temporal leakage
In a pooled training set, the train/test split must be station-consistent:
- Do **not** train on Jamshedpur 2020 and test on Anandpur 2020 — concurrent observations from
  correlated stations would leak temporal information between the sets.
- **Correct approach:** Split by calendar year. All stations' 2014–2019 data = train; all stations'
  2020 data = test. This prevents any temporal leakage between stations.

### Station leakage
When a station is held out for evaluation:
- Exclude that station's data entirely from training.
- If two stations are on the same river (Jamsholaghat + Jamshedpur on Subarnarekha), holding out
  one while training on the other leaks river-specific behaviour. This is acceptable for a "station
  generalization" test but must be reported as "within-river generalization", not "cross-river generalization".

### Basin leakage
Brahmani (Jenapur) and Baitarani (Anandpur, Akhuapada) share a combined basin label
("Brahmani and Baitarni") in INDOFLOODS. These rivers are geographically adjacent and may respond
to correlated rainfall. When holding out the Baitarani basin, avoid training on Jenapur data if the
research goal is fully independent basin test — this is a conservative choice but reduces training data further.

---

## 8. Station-Held-Out Validation Design

**Purpose:** Test whether a model trained on other stations can predict WL at an unseen station.
This is the most demanding test of generalization in a pooled model.

**Protocol:**
1. Normalize each station using exceedance anomaly (WL − warning_level).
2. Add station identity as a categorical feature (learned during training but not available for held-out station at inference).
3. For the held-out station: use **no station identity feature** (or use a "new station" embedding) — otherwise the model cannot genuinely generalize.
4. Evaluate on the held-out station using all available pairs as the test set.

**Expected outcome:**
- Subarnarekha → Subarnarekha held-out: good performance expected (same river dynamics).
- Brahmani → Baitarani held-out: moderate performance (different rivers, same region).
- Mixed-basin training → Brahmani held-out: conservative test; performance depends on basin similarity.

---

## 9. Does Pooling Automatically Improve Performance?

**No.** Pooling only helps if:
1. The model learns generalizable hydraulic patterns (level persistence, monsoon seasonality) shared across stations.
2. The normalization removes station-specific biases effectively.
3. The training data volume gain outweighs the noise introduced by cross-station variability.

**When pooling may hurt:**
- If Anandpur (Baitarani) has fundamentally different WL dynamics than Jamsholaghat (Subarnarekha),
  training on both may confuse the model.
- If the normalization is imperfect (e.g., Jamshedpur's unusual datum range), residual cross-station
  signal may dominate.

**Recommended approach:** Train single-station baselines first. Compare held-out RMSE for single-station
vs. pooled models. Only adopt pooling if it demonstrably improves held-out station performance.

---

## 10. Pooling Feasibility Verdict

| Criterion | Assessment |
|-----------|-----------|
| River/basin compatibility | ✅ All in same physiographic region; physically justified |
| Datum normalization | ✅ Exceedance anomaly available for all 7 stations |
| Observation overlap | ✅ 2014 and 2019 monsoon seasons overlap across all 5 primary stations |
| Temporal leakage | ✅ Controllable with strict year-based split |
| Station leakage | ✅ Manageable with correct held-out design |
| Pooling benefit | ⚠️ Unverified — requires comparison to single-station baselines |
| Adityapur exclusion | ✅ Both files excluded (REJECTED + data quality failure) |
| Govindpur | ⚠️ UNRESOLVED — do not pool until river identity is confirmed |
