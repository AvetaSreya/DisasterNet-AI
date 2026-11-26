# Recommendation: Research-Informed Flood Label Strategy
## DisasterNet AI — Milestone 2C.1
**Date:** 2026-11-17 | **Decision authority:** User approval required before any change to project scope or model training.

---

## Decision

**CONDITIONAL GO FOR FURTHER DATA ACQUISITION**  
(for regression track in parallel — see §4)

The current dataset does not support model training for the approved next-calendar-day flood-onset classification target (Target A). The recommendation is to pursue two parallel actions:

1. **Acquire pre-2014 CWC data** for Anandpur (gauge-739) via India-WRIS manual download — this is the most direct path to making Target A viable.
2. **Develop a water-level regression baseline** (Target C) using the existing 3,498 valid next-day pairs across 7 stations — this is feasible now within the 12-week timeline and provides a scientifically defensible interim deliverable.

---

## 1. Audit Results Summary

### Positive examples
| Station | Gauge | Onset positives | Occurrence days | Match |
|---------|-------|----------------|----------------|-------|
| Anandpur | 739 | **3** | 5 | PROBABLE |
| Jamsholaghat | 727 | **1** | 1 | CONFIRMED |
| Jenapur | 759 | **1** | 1 | PROBABLE |
| Govindpur | 707 | PENDING (UNRESOLVED) | PENDING | UNRESOLVED |
| **Total confirmed** | | **5** | **7** | |

### Station matches
- **CONFIRMED**: 3 stations (Jamsholaghat, Jamshedpur, Rajghat)
- **PROBABLE**: 3 stations (Anandpur, Jenapur, Akhuapada)
- **UNRESOLVED**: 1 station (Govindpur — Burhabalang vs. Subernarekha discrepancy)
- **REJECTED**: 1 file (Adityapur — different station from gauge-308)

### Negative examples (revised)
- **Defensible negatives**: **1,865** (within INDOFLOODS coverage period, CONFIRMED/PROBABLE match, outside exclusion zone)
- **Uncertain negatives**: 3,747 (outside INDOFLOODS record period or identity problems)
- **Previously reported 5,612 is revised down to 1,865 defensible.**

### Additional data quality finding
- Anandpur 2021-2025 contains **1 confirmed sensor spike** (944.51 m on 2025-05-17; actual danger level 38.36 m). Must be removed before any training.

---

## 2. Forecast-Time Feasibility

The CWC `Data Acquisition Time` column records the sensor reading timestamp. For a research next-calendar-day target:
- **Input window**: all CWC hourly observations on day D (up to 23:30 IST).
- **Forecast issuance**: modelled as midnight D → D+1 (end-of-day aggregation).
- **Target**: INDOFLOODS event start on D+1 (onset) or CWC water level on D+1 (regression).
- **Publication delay**: CWC CKAN data publication delay is **unknown** — this remains a **research target** only, not an operational forecast. This distinction must be preserved in all reporting.

No forecast-time feasibility barrier exists for the regression target (C). For onset (A), the barrier is data scarcity, not forecast timing.

---

## 3. Validation Feasibility

| Validation type | Onset (A) | Occurrence (B) | Regression (C) |
|----------------|-----------|---------------|---------------|
| Chronological split | ❌ | ❌ | ✅ (train 2014–2018, test 2019–2020) |
| Event-grouped CV | ❌ | ❌ | N/A |
| Station-held-out | ❌ | ❌ | ✅ (6 stations, 3 basins) |
| Basin-held-out | ❌ | ❌ | ✅ (Subarnarekha / Baitarani / Brahmani) |

**Planning criterion (not a universal statistical rule):** For event-grouped cross-validation of onset classification to be meaningful in this project, approximately **20 or more independent positive events** across at least 3 stations would be needed to form temporal folds with ≥ 2 positives each. This is a project-specific planning criterion based on the validation design requirements, not a statistical law.

---

## 4. Option-by-Option Recommendation

### Option A — Retain next-calendar-day flood-onset classification (approved target)
**Status: NO-GO for training. Continue as research goal.**  
5 confirmed onset positives is insufficient for training or evaluation (see Shyalika et al. 2023 — "extremely rare" regime at 0.27% positive rate). Do not train a classifier on this target until positives increase to at least 20 independent events.  
**Keep the approved target. Do not change it. Revisit after data acquisition.**

### Option B — Investigate daily flood-occurrence classification
**Status: NO-GO. Do not pursue.**  
7 occurrence-positive days (largely within the same events that produce the 5 onset positives) adds minimal independent information. Within-event days are autocorrelated and do not constitute independent samples. This target is less operationally useful than onset (flooding has already started when occurrence fires). **Not recommended as an alternative target.**

### Option C — Water-level regression (parallel track)
**Status: CONDITIONAL GO — feasible within current dataset.**  
3,498 valid next-day water-level pairs across 6 verified stations. No class imbalance. Official warning and danger thresholds available from INDOFLOODS metadata. Scientifically aligned with the literature (Asif et al. 2025 — 24–48 h lead time regression is a well-validated approach). Validation feasible (chronological + station-held-out + basin-held-out).  
**Recommended as an immediate parallel track.** This does NOT change the approved target — it investigates a complementary task that is feasible within the current 12-week timeline. **Requires separate explicit approval before model training begins.**  
Data preparation steps needed:
  1. Remove Anandpur 2021-2025 sensor spike (1 row: 2025-05-17 18:30, 944.51 m).
  2. Construct daily aggregates (D max, D last, D mean) from hourly CWC observations.
  3. Normalize by station (exceedance from warning level, or WL/danger_level).
  4. Create next-day pairs.
  5. Document chronological split boundaries.

### Option D — Retain Mahanadi focus while postponing training
**Status: Appropriate. No change needed.**  
Mahanadi basin has 1 gauge (Naraj, gauge-734) with 1 event (2018-07-23). No CWC data available for Naraj through CKAN. The 6 India-WRIS Mahanadi main-stem stations remain inaccessible. This is an irresolvable data gap in the near term. Continue monitoring for data access while the project operates on the Brahmani–Subarnarekha multi-station dataset as the methodological development testbed.

---

## 5. Pre-2014 Anandpur Data Hypothesis

Of gauge-739's 78 historical events, **73 predate 2014-06-16** (the CWC CKAN coverage start). Of those 73, by applying the onset rule (observation on D, event starts D+1), the theoretical maximum number of additional onset positives is 73 — but only if:
- CWC pre-2014 observations exist on the day before each event start.
- Those days are not in an exclusion zone.
- Station identity remains PROBABLE for the same gauge.

**Current workspace has no pre-2014 CWC data for Anandpur.** The hypothesis that pre-2014 data would yield ~36–40 additional positives (from the Milestone 2C recommendation) was based on the assumption that daily CWC observation coverage is similar to the post-2014 CKAN period (28% day coverage rate × 73 events ≈ 20 positives; with monsoon-season bias toward data availability, the estimate could reach 30–40). This remains **unverified** — it is a planning estimate, not a confirmed figure.

**To verify this hypothesis:** Manually download pre-2014 Anandpur water-level records from the India-WRIS portal (requires browser-based authentication). This is the highest-priority data acquisition action for Target A viability.

**Risk:** India-WRIS may not have pre-2014 digital records for this station. If pre-2014 data is unavailable or covers only a subset of years, the actual additional positive count may be significantly lower than 36–40.

---

## 6. Recommended Next Milestone

**Milestone 2C.2: Parallel Tracks**

**Track 1 (Target A data acquisition — requires explicit approval):**
- Provide exact India-WRIS browser download instructions for Anandpur (gauge-739) pre-2014 water-level records.
- After download: apply onset rule and count verified additional positives.
- If confirmed positives ≥ 20: proceed to Milestone 3 (feature engineering + Random Forest training approval request).
- If confirmed positives < 20: reassess.

**Track 2 (Target C regression development — requires separate explicit training approval):**
- Remove Anandpur 2021-2025 spike (1 row).
- Construct daily WL aggregates for all 7 station files.
- Build regression dataset with chronological split.
- Provide for approval before training.

---

## 7. What This Recommendation Does NOT Do

- Does not change the approved project target (next-calendar-day onset classification).
- Does not approve model training.
- Does not add stations based on proximity alone.
- Does not create synthetic labels.
- Does not modify the Mahanadi geographic focus.
- Does not resolve the Govindpur station identity discrepancy (remains UNRESOLVED pending official documentation).
- Does not accept Adityapur as a proxy for Jamshedpur.

---

*Stop here. Waiting for explicit user approval before any further scope change, data download, or model training.*
