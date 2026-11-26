# Milestone 2D — Research-Informed Recommendation
**Date:** 2026-11-23 | **Task 8**
**Decision authority:** User approval required before dataset finalization, target change, or model training.

---

## 1. Executive Summary

> **CONDITIONAL GO — Water-Level Regression is feasible and scientifically defensible.**
> **NO-GO for all classification targets (onset and occurrence) with current data.**
> **This recommendation does not change the approved project target.**

The water-level regression investigation confirms that ~3,498 valid next-day pairs are available
across 7 verified stations in 3 basins, with no class imbalance, official thresholds for all stations,
and three defensible validation designs. This constitutes a viable interim research task for the
DisasterNet AI project within the 12-week timeline.

The original next-day flood-onset classification target remains documented and must not be removed.
It should be revisited if pre-2014 CWC data is obtained for Anandpur (gauge-739).

---

## 2. Comparison of Three Forecasting Targets

### Target A — Next-Calendar-Day Flood-Onset Classification

| Dimension | Assessment |
|-----------|-----------|
| Definition | Binary: does an INDOFLOODS event start on D+1? |
| Confirmed positives | **5** (after quality audit and station identity review) |
| Defensible negatives | **1,865** |
| Class imbalance | ~1:373 |
| Rarity classification | Extremely rare (Shyalika et al. 2023) |
| Validation feasibility | ❌ INFEASIBLE — no temporal fold contains ≥ 2 positives |
| Training decision | **NO-GO** |
| Path to GO | Manual India-WRIS download for Anandpur pre-2014 (theoretical max: 73 additional events) |
| Project role | **Retained as primary research objective; deferred pending data acquisition** |

### Target B — Next-Calendar-Day Flood-Occurrence Classification

| Dimension | Assessment |
|-----------|-----------|
| Definition | Binary: is an INDOFLOODS event occurring on D+1? |
| Confirmed positive days in CWC window | **7** |
| Defensible negatives | 1,865 |
| Added value over Target A | Minimal — only 2 extra within-event days (autocorrelated) |
| Validation feasibility | ❌ INFEASIBLE |
| Training decision | **NO-GO** |
| Project role | **Not recommended as alternative target** |

### Target C — Next-Day River Water-Level Regression

| Dimension | Assessment |
|-----------|-----------|
| Definition | Continuous: what is the daily maximum (or mean) WL at station on D+1? |
| Valid D→D+1 pairs | **~3,498 total** (5 primary stations + 2 limited stations) |
| Class imbalance | None |
| Validation approaches | ✅ Chronological, rolling-origin, station-held-out, basin-held-out |
| Flood-event labelling required | No |
| Official thresholds available | Yes — all 7 stations (from INDOFLOODS metadata) |
| Training decision | **CONDITIONAL GO — requires separate explicit approval** |
| Project role | **Recommended as near-term parallel track** |

---

## 3. Verified Evidence

The following facts are established from actual source file inspection (not summaries):

1. **CWC data coverage:** All 10 files start between 2014-06-16 and 2019-06-12. No file contains pre-2014 observations.
2. **Valid pairs (daily max target):** 647 (Anandpur 1991-2020), 1,014 (Anandpur 2021-2025), 399 (Jamsholaghat), 647 (Jenapur), 649 (Jamshedpur), 72 (Akhuapada), 70 (Rajghat) = **~3,498 total**.
3. **High-water pairs** (input WL > warning): 14 at Anandpur 1991-2020, 5 at Anandpur 2021-2025, 4 at Jamsholaghat, 4 at Jenapur, 4 at Rajghat, 10 at Akhuapada (warning=danger, so caution).
4. **Official thresholds:** Available for all 7 stations from INDOFLOODS metadata. Akhuapada has warning = danger (possible metadata issue — noted but not corrected).
5. **Anomalies identified:**
   - Anandpur 2021-2025: 1 spike at 944.51 m (2025-05-17 18:30) — LIKELY_ERROR, single row.
   - Adityapur 2021-2025: Systemic failure (WL 125–1,235 m, 9,768 consecutive jumps > 5 m) — excluded.
   - Anandpur 1991-2020 and Jamshedpur: Zero WL readings present — likely sensor-offline codes, must be excluded from pair construction.
6. **Fixed-time consistency:** 08:30 IST is the best single fixed observation time (78–90% coverage at 5 of 7 primary stations).
7. **Flood seasons:** Anandpur covers 8 (2014,2019,2020,2021–2025); Jamsholaghat 2; Jenapur 3; Jamshedpur 3.

---

## 4. Planning Assumptions (Not Yet Verified)

1. Zero WL values in Anandpur and Jamshedpur are sensor codes, not genuine measurements. This is consistent with the gauge datum context but not confirmed by CWC documentation.
2. The 08:30 IST fixed reading is a standard CWC daily reporting time. This is inferred from coverage data, not stated in CWC CKAN metadata.
3. Applying per-station exceedance normalization (WL − warning_level) will produce comparable normalized features across stations. This requires verification at dataset-build time.
4. Pre-2014 Anandpur CWC data exists at India-WRIS and covers the monsoon seasons that produced the 73 pre-2014 INDOFLOODS events. This remains an **unverified hypothesis**.

---

## 5. Research Recommendations

Based on the literature (Asif et al. 2025; Santos et al. 2025; Shyalika et al. 2023; Yu et al. 2025):

1. **Daily maximum WL is the preferred regression target.** It is the most flood-relevant daily statistic, available without future leakage (all observations ≤ 23:30 IST on D), and directly comparable against official warning/danger thresholds. Mean WL requires all-day observations and is confounded by missing intra-day readings.

2. **The persistence baseline must be established first.** Any trained model must be compared against predicting "D+1 WL = last observation on D". Given strong WL autocorrelation, the bar for a useful model is higher than it appears.

3. **NSE is the appropriate primary hydrological metric.** Per-station NSE should be reported, not just aggregate RMSE. NSE < 0 (worse than mean-flow prediction) would indicate model failure.

4. **High-water period performance must be reported separately.** The 14–15 high-water days at Anandpur represent the most critical prediction window for flood warning. Standard overall metrics will be dominated by the low-flow majority.

5. **Single-station baselines before pooling.** Fit and evaluate a persistence model and a simple linear regression per station before attempting cross-station pooling.

---

## 6. Unresolved Limitations

| Limitation | Consequence | Path to resolution |
|-----------|------------|-------------------|
| CWC publication latency unknown | Cannot claim operational forecasting | Document as research target; contact CWC for latency data |
| Govindpur river identity UNRESOLVED | 72 pairs from 2014 excluded | Official hydrological survey confirmation needed |
| Adityapur 2021-2025 systemic failure | 1,304 pairs excluded | Verify data provenance with CWC CKAN; potential corrupt export |
| Zero WL readings in Anandpur/Jamshedpur | Unknown exact count of excluded pairs | Verify zero-WL interpretation with CWC station documentation |
| Anandpur 2021-2025 high gap count (130 day-gaps) | Irregular training signal | Use daily max aggregation; document gaps explicitly |
| IMD rainfall features not joined | Cannot include antecedent rainfall | Requires IMD spatial join (separate milestone) |
| Pre-2014 CWC data unavailable | Onset classification NO-GO | Manual India-WRIS download (Milestone 2C.2 Track 1) |

---

## 7. 12-Week Timeline Considerations

The DisasterNet AI project has 12 weeks total and must also deliver:
- GIS / geographic routing components
- Resource management module
- Dashboard / reporting interface
- Documentation and testing

**Recommended time allocation for forecasting component:**

| Activity | Weeks | Prerequisite |
|----------|-------|-------------|
| Dataset finalization (this milestone) | 0.5 | This report + explicit approval |
| Zero-WL exclusion + spike flagging + daily aggregation | 0.5 | Approval |
| Regression pair dataset build | 0.5 | Above |
| Persistence baseline evaluation | 0.5 | Pair dataset |
| Single-station regression model (1 station) | 1.0 | Explicit training approval |
| Multi-station pooled model | 1.5 | Above + single-station results |
| Validation and reporting | 1.0 | Above |
| **Total forecasting** | **5.5 weeks** | |

This leaves ~6.5 weeks for the other three project components, which is tight but feasible if the
regression track stays focused on a defensible single architecture.

---

## 8. Recommended Next Milestone

**Milestone 2D.1: Regression Dataset Finalization** *(requires explicit approval to proceed)*

Steps:
1. Exclude zero WL readings from all station files (document exact row counts).
2. Exclude Anandpur 2021-2025 spike row (2025-05-17 18:30, WL = 944.51 m) from daily aggregation — do not delete from source file.
3. Exclude Adityapur 2021-2025 from all regression computations.
4. Compute daily max WL per station per day from clean hourly observations.
5. Construct D→D+1 pair dataset with features: D_max_wl, D_mean_wl, D_last_wl, D-1_max_wl, D-2_max_wl, D-3_max_wl, D_wl_exceedance (WL−warning_level), station_id, day_of_year, monsoon_flag.
6. Apply per-station exceedance normalization.
7. Record valid pair counts and document all exclusions.
8. Report the persistence baseline RMSE, MAE, R² and NSE per station.
9. Present dataset summary for approval before any model training.

**Parallel track (Milestone 2C.2 Track 1):**
Provide India-WRIS manual download instructions for Anandpur pre-2014 water-level records.
Await user download and supply. Apply onset labelling rule. Count verified additional positives.

---

## 9. What This Recommendation Does NOT Do

- Does not change the approved project target (onset classification).
- Does not approve model training (requires separate explicit approval).
- Does not merge Govindpur observations into the regression dataset.
- Does not use Adityapur observations for regression.
- Does not claim operational flood forecasting capability.
- Does not modify any source file.
- Does not apply SMOTE or synthetic label generation.
- Does not change the project title or scope.

---

*Stopped. Waiting for explicit approval before dataset finalization, target change or model training.*
