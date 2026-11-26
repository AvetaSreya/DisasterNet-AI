# Forecast Target Comparison
## DisasterNet AI — Research-Informed Label Strategy Assessment
**Date:** 2026-11-17 | **Status:** Evidence audit. No model training.

---

## Summary Table

| Criterion | A — Onset Classification | B — Occurrence Classification | C — WL Regression |
|-----------|--------------------------|-------------------------------|---------------------|
| Target | Binary: event starts D+1? | Binary: event ongoing D+1? | Continuous: WL on D+1 |
| Positives | **5** confirmed | **7** occurrence-days | N/A |
| Negatives | **1,865** defensible | **1,865** defensible | N/A |
| Total usable pairs | 1,870 | 1,872 | **~3,498** |
| Independent flood events | 5 | 7 days (not independent) | N/A |
| Class imbalance | ~1:373 | ~1:267 | None |
| Validation feasibility | ❌ INFEASIBLE | ❌ INFEASIBLE | ✅ FEASIBLE |
| Training decision | NO-GO | NO-GO | **Conditional GO** |
| Scientific value | High (operational use case) | Moderate | High (operational + diagnostic) |

---

## Target A — Next-Calendar-Day Flood-Onset Classification

### Definition
Day D is a valid training example with label = 1 if and only if:
1. A valid CWC water-level observation exists on day D at a station with CONFIRMED or PROBABLE identity match to an INDOFLOODS gauge.
2. An INDOFLOODS event record starts on D+1 at the matched gauge.
3. Day D is not inside the exclusion zone (event window + 2 recession days).

Label = 0 (negative) if D is outside all exclusion zones AND D falls within the INDOFLOODS event-record coverage period for that gauge.

### Numbers (verified from actual data)
- Confirmed positives: **5** (3 Anandpur, 1 Jamsholaghat, 1 Jenapur)
- Defensible negatives: **1,865**
- Stations: 3 (gauges 739, 727, 759)
- CWC window: 2014-06-16 → 2020-12-31 (Anandpur, Jenapur), 2014-06-17 → 2020-03-18 (Jamsholaghat)

### Scientific Advantages
- Directly maps to the operational use case: issue a flood warning 24 hours before onset.
- Each positive corresponds to exactly one independent flood event (no within-event autocorrelation).
- Ground truth (INDOFLOODS threshold crossing) is physically meaningful and officially designated.

### Scientific Limitations
- **5 positives is not a viable training set** for any classifier. The literature (see §6 — Shyalika et al. 2023) identifies datasets with < 20 rare-class examples as "extremely rare", where standard classifiers collapse to trivial majority-class prediction.
- Class imbalance of ~1:373 means accuracy is not a meaningful metric; even precision/recall at this scale cannot be reliably estimated from held-out data.
- The CWC pre-2014 coverage gap eliminates ~93% of historical INDOFLOODS events.
- No path to increase onset positives without manually downloading pre-2014 data from India-WRIS.

### Validation Feasibility
- Chronological train/test split: **impossible** — there are no temporal folds with ≥ 2 positives each.
- Event-grouped cross-validation: **impossible** — ≤ 3 events per station.
- Station-held-out: **not meaningful** — holding out 1 of 3 stations leaves ≤ 2 events in training.

---

## Target B — Next-Calendar-Day Flood-Occurrence Classification

### Definition
Day D is a training example with label = 1 if D+1 falls within any INDOFLOODS event interval `[Start Date, End Date]` at the matched station. Label = 0 if D+1 is outside all intervals.

Note: This target predicts whether flooding is **continuing** on D+1, which is a different question from onset. A model could achieve high precision by simply predicting "flood if already in flood" — this is not useful for early warning.

### Numbers (verified)
- Occurrence-positive days in CWC window: **7** (Anandpur 5, Jamsholaghat 1, Jenapur 1)
- Defensible negatives: **1,865**
- Total usable pairs: 1,872

### Critical Issue — Within-Event Autocorrelation
For gauge-739 (Anandpur), historical events have mean duration 1.56 days. In the CWC window, 5 event days span 3 separate events. Within-event days are serially dependent (high within-event autocorrelation), so treating them as 7 independent positives overestimates effective sample size. At Jamsholaghat, mean event duration is 2.78 days; Jenapur 1.96 days.

**7 positives** (some autocorrelated within events) is even less viable than 5 onset positives as an independent sample.

### Scientific Limitations
- Occurrence targets are less useful for early warning (by definition, flooding has already started when D is in-event).
- Within-event positive days violate the independent-observations assumption required for most classifiers and cross-validation schemes.
- **Still infeasible** for training or evaluation.

---

## Target C — Next-Day River Water Level Regression

### Definition
Input: daily aggregated CWC water level on day D (max, min, mean, or last reading computed from hourly observations up to forecast issuance time).  
Target: daily mean or maximum CWC water level on D+1.  
No INDOFLOODS event label required.

### Numbers (verified from actual CWC data)

| Station file | Next-day pairs | WL range (m) | Warning level (m) | Danger level (m) | Monsoon seasons |
|---|---|---|---|---|---|
| Anandpur 1991-2020 | 647 | 0.0–43.75 | 37.44 | 38.36 | 3 (2014,2019,2020) |
| Anandpur 2021-2025 | 1,014 | 32.5–944.51* | 37.44 | 38.36 | 5 (2021–2025) |
| Jamsholaghat | 399 | 0.64–49.66 | 48.32 | 49.16 | 2 (2014,2019) |
| Jenapur | 647 | 0.04–23.29 | 22.0 | 23.0 | 3 (2014,2019,2020) |
| Jamshedpur | 649 | 0.0–122.22 | 122.5 | 123.5 | 3 (2014,2019,2020) |
| Akhuapada | 72 | 15.55–20.62 | 17.83 | 17.83 | 1 (2014) |
| Rajghat | 70 | 0.76–10.23 | 9.45 | 10.36 | 1 (2014) |
| **Total** | **~3,498** | | | | |

*Anandpur 2021-2025 contains 1 confirmed sensor spike (944.51 m; must be removed before training). After spike removal, max WL = 43.75 m — consistent with the 1991-2020 file.

**Data quality note:** Jamshedpur warning level (122.5 m) is unusually high relative to observed max (122.22 m). This appears to be an elevation-based datum (metres above sea level), not depth above riverbed. Same datum assumed across both CWC and INDOFLOODS for this station. All other stations show observed WL well below danger level in most records.

### Forecast-Time Feasibility
- Daily maximum on D computed from hourly observations up to 23:30 IST uses no D+1 data.
- Last observation of D (typically 23:30 IST) is a suitable single-timestamp feature.
- CWC publication delay is unknown — this is a **research target**, not operational.
- For a research model: forecast issued at 00:00 IST on D+1 using D daily aggregates is defensible.

### Scientific Advantages
- **3,498 next-day pairs** is a training-feasible quantity with no class imbalance problem.
- Official warning and danger thresholds available for all 7 stations — predicted levels can be compared against thresholds post-hoc to derive a flood alert.
- Water level exhibits strong day-to-day autocorrelation (hydrological persistence), making next-day regression well-conditioned and physically meaningful.
- Multi-year, multi-season data available.
- Directly interpretable by hydrologists: predicted level in metres with known threshold context.
- Station-held-out and basin-held-out validation are **feasible** (see Task E).
- Does not require INDOFLOODS event labels — avoids all event-label coverage-gap problems.

### Scientific Limitations
- Predicts level, not flood onset. A threshold must be applied post-hoc to derive a binary alert.
- Cross-station regression requires careful datum normalization (levels are station-specific absolute elevations, not comparable raw).
- Pre-2014 CWC gap limits historical context; most monsoon flood peaks predate coverage.
- Anandpur 2021-2025 has 101 gap periods (max 248 days) due to irregular telemetry — these must be handled as missing, not interpolated.

### Validation Feasibility
- **Chronological split:** Train 2014–2018, test 2019–2020. Feasible for Anandpur, Jamsholaghat (2014+2019), Jenapur, Jamshedpur.
- **Station-held-out:** Train on Subarnarekha stations (Jamsholaghat, Jamshedpur), test on Baitarani (Anandpur, Akhuapada) or Brahmani (Jenapur).
- **Basin-held-out:** Train Subarnarekha + Baitarani, test Brahmani — feasible with 3 basins.
- Minimum test-set size: 70–72 pairs (Akhuapada, Rajghat) — small but evaluable with RMSE/MAE.

---

## Recommendation (Target Selection)

> **Target C (water-level regression) is the only currently feasible forecasting target.** Targets A and B are scientifically sound in design but cannot be trained or evaluated with 5–7 positive examples. They should be **retained as the long-term goal** and revisited if pre-2014 CWC data is obtained for Anandpur (which could increase onset positives to ~36–40 from 5 → see Task F assessment).

Regression output + threshold comparison is a standard operational approach used by CWC and state flood warning services, and is scientifically equivalent to a probabilistic onset forecast when the predicted level is interpreted relative to the warning/danger threshold.

**This recommendation does not change the approved project target.** It identifies regression as a parallel track feasible within the current 12-week timeline, while the approved onset classification target awaits data acquisition.
