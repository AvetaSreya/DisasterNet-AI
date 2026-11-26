# Label Strategy: Event Audit
## DisasterNet AI — Milestone 2C.1 / Research-Informed Assessment
**Date:** 2026-11-17  
**Role:** Senior hydrological data engineer, hydrologist and ML research auditor  
**Status:** Evidence audit only. NO model training.

---

## 1. How INDOFLOODS Defines a Flood Event

According to Kuntla and Saharia (2025), INDOFLOODS defines a flood event at a gauging station as a continuous period during which the river **water level or streamflow exceeds the officially designated warning or danger threshold** at that station. Each event record contains:

- `Start Date` — the calendar date on which the threshold was first exceeded.
- `End Date` — the calendar date on which the level last exceeded the threshold.
- `Peak Flood Level (m)` — maximum recorded level during the event.
- `Peak FL Date` — date of peak occurrence.
- `Event Duration (days)` — `End Date − Start Date + 1`.
- `Time to Peak (days)`, `Recession Time (day)`, `Flood Volume (cumec)`.

**Key implications for labelling:**

1. The event start and end dates are **calendar dates, not timestamps**. Sub-daily timing of threshold crossing is not recorded.
2. An event with `Start Date = End Date` has duration 1 day: the threshold was exceeded and receded within the same calendar day, or the precision of recording is daily.
3. INDOFLOODS events are **hydrologically-triggered**: they record threshold-exceedance periods, not arbitrary time windows.
4. The `Warning Level` and `Danger Level` metadata columns in `metadata_indofloods.csv` provide the gauge-specific thresholds used.

**Verified from actual data (`floodevents_indofloods.csv`, 4,548 rows):**

| Statistic | Value |
|-----------|-------|
| Total events | 4,548 |
| Events with valid start + end | 4,548 (0 NaT) |
| Median duration | 2 days |
| Mean duration | 10.4 days (inflated by 85 outliers > 30 days, max = 11,147 days — probable data error or multi-year sensor fault) |
| Single-day events (duration = 1) | 1,766 (38.8%) |
| Events > 30 days | 85 (1.9%) |

**For the 4 verified matched gauges (739, 727, 759, 308 — 144 total events combined):**

| Statistic | Value |
|-----------|-------|
| Mean duration | 1.76 days |
| Median duration | 1 day |
| Max duration | 10 days |
| Single-day events | ~52–70% depending on gauge |

Events at these gauges are predominantly short (1–3 days), reflecting fast-responding river systems.

---

## 2. Why Event Counts and Positive Daily Sample Counts Differ

This is the central label-count asymmetry.

### For next-calendar-day onset classification

The **onset rule** produces at most **one positive example per event** — specifically the day *before* the event starts (day D where event starts D+1). 

Additional reasons onset positives are fewer than events:
1. No CWC observation exists on D (the CKAN telemetry starts 2014-06-16; most events predate this).
2. D falls inside an exclusion zone (preceding event's recession period overlaps D).
3. Station identity is UNRESOLVED, so the event cannot be used at all.

**Verified count (4 stations):**

| Station | Total events | In CWC window | Onset positives |
|---------|-------------|---------------|----------------|
| Anandpur (gauge-739) | 78 | 5 | 3 |
| Jamsholaghat (gauge-727) | 18 | 1 | 1 |
| Jenapur (gauge-759) | 28 | 2 | 1 |
| Jamshedpur (gauge-308) | 20 | 1 | 0 |
| **Total** | **144** | **9** | **5** |

The ratio of events-in-window to onset-positives (9 → 5) reflects two further events where D−1 had no observation (Anandpur 2015-07-27, 2017-07-23; Jenapur 2017-07-28). These are **not data quality problems** — they are genuine coverage gaps within the CKAN telemetry.

### For daily occurrence classification

The **occurrence rule** produces one positive label per calendar day on which the gauge is in flood (all days within the event interval). Since median event duration is 2 days at matched stations, occurrence positives are roughly 1.5–2× the event count — but only if CWC observations exist on those event days.

**Verified count (4 stations, in CWC window only):**

| Station | Events in window | Occ positive days in CWC |
|---------|-----------------|--------------------------|
| Anandpur | 5 | 5 |
| Jamsholaghat | 1 | 1 |
| Jenapur | 2 | 1 |
| Jamshedpur | 1 | 0 |
| **Total** | **9** | **7** |

Occurrence adds only 2 extra positive days over onset (the within-event days beyond the first day that happen to have CWC observations).

---

## 3. Whether Daily Occurrence Labels Can Be Derived

**Yes, technically.** The INDOFLOODS event intervals (Start Date → End Date inclusive) define the flood period. Any CWC observation day that falls within this interval can be labelled positive (flood occurring). Days outside all event intervals are candidate negatives (subject to coverage checks).

**Critical caveat — autocorrelation within events:**  
For gauge-739 (Anandpur), 78 events produce 122 total event-days historically. The within-event days (days after the first day) are **not independent observations** — water level on day 2 of an event is strongly predicted by day 1. Treating all event-days as independent positive examples inflates the apparent sample size without adding independent information. The autocorrelation fraction at Jamsholaghat is 32/1 = 32 auto-correlated days per positive day — this gauge has long events (mean 2.78 days) but only 1 event in the CWC window.

**Practical result:** Occurrence labels add minimal independent positive examples beyond onset labels in the current CWC coverage window.

---

## 4. Whether Event Labels and CWC Observations Refer to the Same Station

This is verified in the Task B station identity audit. Summary:

| Station | Match category | Evidence |
|---------|---------------|---------|
| Anandpur / gauge-739 | PROBABLE | 5 m coord diff, same river (Baitarani), minor name spelling |
| Jamsholaghat / gauge-727 | CONFIRMED | 4 m coord diff, identical name, identical river |
| Jenapur / gauge-759 | PROBABLE | 1,202 m coord diff (notable), identical name, same river+basin |
| Jamshedpur / gauge-308 | CONFIRMED | 5 m coord diff, identical name, identical river |
| Govindpur / gauge-707 | UNRESOLVED | River name discrepancy (Burhabalang vs Subernarekha) |
| Adityapur / gauge-308 | REJECTED | 5,120 m from gauge-308; different station |

**All positive examples derived from UNRESOLVED or REJECTED stations must be excluded from confirmed counts.**

---

## 5. Whether Available Data Supports Reliable Negative Labels

The Task C negative audit reveals significant nuance. The 5,612 defensible negative count reported in Milestone 2C was **not fully audited for INDOFLOODS event record coverage**.

After applying the coverage check (observation date must fall within the INDOFLOODS data record period for that gauge):

| Category | Days |
|----------|------|
| **Defensible negatives** (CONFIRMED/PROBABLE match + within INDOFLOODS record period + not in exclusion zone) | **1,865** |
| **Uncertain negatives** (outside INDOFLOODS record period, or REJECTED/UNRESOLVED station) | **3,747** |
| **Excluded** (inside event/recession window) | **20** |
| Positive-D days | 6 |

**The revised defensible negative count is 1,865, not 5,612.**

The 3,747 uncertain negatives are principally:
- Observations after the INDOFLOODS data end date (2020-05-27) — if events occurred after this cutoff they are unrecorded in INDOFLOODS.
- All Adityapur observations (1,852 days) — station identity REJECTED.
- All Govindpur observations (73 days) — station identity UNRESOLVED.
- Akhuapada 2014 observations (78 days) — before INDOFLOODS data start for this gauge.
- Rajghat 2014 observations (77 days) — before INDOFLOODS data start for this gauge.

**Recommendation:** Use only the 1,865 confirmed defensible negatives for any classification training. The 3,747 uncertain negatives may be used as unlabelled data or retained as negatives for regression targets where the label is a measured value rather than an event indicator.
