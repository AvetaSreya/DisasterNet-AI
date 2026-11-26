# Real Data Alignment Report
**DisasterNet AI — Milestone 2B**  
**Date:** 2026-11-09  

---

## 1. Station-Level Identity Verification

### 1.1 INDOFLOODS Gauges (Watershed-Adjacent Scope)

14 stations identified in Phase-1 analysis:

| Station | INDOFLOODS Gauge | Basin | State | Lat | Lon | INDOFLOODS Record | Events |
|---------|-----------------|-------|-------|-----|-----|-------------------|--------|
| Jagdalpur | INDOFLOODS-gauge-130 | Godavari | Chhattisgarh | 19.1081 | 82.0228 | 1965-06-01→2020-05-27 | 123 |
| Srikakulam | INDOFLOODS-gauge-85 | East flowing rivers between Mahanadi and Pennar | Andhra Pradesh | 18.3133 | 83.8842 | 1990-08-25→2020-05-27 | 83 |
| Anandapur | INDOFLOODS-gauge-739 |  Brahmni - Baitarni | Odisha | 21.2111 | 86.1206 | 1972-03-07→2020-05-27 | 78 |
| Govindapur (nh5 road bridge) | INDOFLOODS-gauge-707 | Subernarekha | Odisha | 21.55 | 86.92 | 1992-03-07→2020-05-27 | 48 |
| Kashinagar | INDOFLOODS-gauge-768 | East flowing rivers between Mahanadi and Pennar | Odisha | 18.8483 | 83.8731 | 2014-01-01→2020-05-27 | 45 |
| Purushottampur | INDOFLOODS-gauge-715 | East flowing rivers between Mahanadi and Pennar | Odisha | 19.5167 | 84.8833 | 1989-06-14→2020-05-27 | 34 |
| Jenapur | INDOFLOODS-gauge-759 |  Brahmni - Baitarni | Odisha | 20.8897 | 86.0142 | 1990-01-01→2020-05-27 | 28 |
| Gunupur | INDOFLOODS-gauge-724 | East flowing rivers between Mahanadi and Pennar | Odisha | 19.0833 | 83.8056 | 1989-06-15→2020-05-27 | 28 |
| Jamshedpur | INDOFLOODS-gauge-308 | Subarnarekha | Jharkhand | 22.8156 | 86.2161 | 1972-02-01→2020-05-27 | 20 |
| Jamsholaghat | INDOFLOODS-gauge-727 | Subarnarekha | Odisha | 22.2197 | 86.7167 | 2004-06-17→2020-05-27 | 18 |
| Rajghat | INDOFLOODS-gauge-731 | Subarnarekha | Odisha | 21.7678 | 87.1642 | 2017-01-01→2020-05-27 | 11 |
| Rengali dam u/s | INDOFLOODS-gauge-705 | Brahmani and Baitarni | Odisha | 21.29 | 85.03 | 2018-07-01→2019-08-20 | 1 |
| Akhuapada | INDOFLOODS-gauge-694 |  Brahmni - Baitarni | Odisha | 20.9156 | 86.2747 | 2018-01-01→2020-05-27 | 1 |
| Naraj | INDOFLOODS-gauge-734 | Mahanadi | Odisha | 20.475 | 85.775 | 2018-01-01→2020-05-27 | 1 |


### 1.2 Mahanadi Basin Classification

| Station | True Mahanadi Basin? | Basis |
|---------|---------------------|-------|
| Naraj (gauge-734) | ✅ YES | INDOFLOODS Basin='Mahanadi' |
| Jagdalpur (gauge-130) | ❌ NO — Godavari | River=Indravati/Godavari |
| Anandapur (gauge-739) | ❌ NO — Brahmani-Baitarni | River=Baitarni |
| Govindapur (gauge-707) | ❌ NO — Subernarekha | River=Burhabalang |
| Jenapur (gauge-759) | ❌ NO — Brahmani-Baitarni | River=Brahmani |
| Jamshedpur (gauge-308) | ❌ NO — Subarnarekha | River=Subarnarekha |
| Others | ❌ NO | East-flowing coastal rivers |

---

## 2. Valid Observation Days

### 2.1 INDOFLOODS Observation Windows

For each watershed-adjacent station, the number of days with verified data records
(defined as the INDOFLOODS station-level `Start_date` to `End_date` span):

| Station | Record Start | Record End | Span (years) | Events | Events in Monsoon (Jun–Oct) |
|---------|-------------|-----------|-------------|--------|---------------------------|
| Jagdalpur | 1965-06-01 | 2020-05-27 | 55.0 | 123 | 117 |
| Srikakulam | 1990-08-25 | 2020-05-27 | 29.8 | 83 | 74 |
| Anandapur | 1972-03-07 | 2020-05-27 | 48.2 | 78 | 78 |
| Govindapur (nh5 road bridge) | 1992-03-07 | 2020-05-27 | 28.2 | 48 | 46 |
| Kashinagar | 2014-01-01 | 2020-05-27 | 6.4 | 45 | 42 |
| Purushottampur | 1989-06-14 | 2020-05-27 | 31.0 | 34 | 30 |
| Jenapur | 1990-01-01 | 2020-05-27 | 30.4 | 28 | 28 |
| Gunupur | 1989-06-15 | 2020-05-27 | 30.9 | 28 | 28 |
| Jamshedpur | 1972-02-01 | 2020-05-27 | 48.3 | 20 | 20 |
| Jamsholaghat | 2004-06-17 | 2020-05-27 | 15.9 | 18 | 18 |
| Rajghat | 2017-01-01 | 2020-05-27 | 3.4 | 11 | 11 |
| Rengali dam u/s | 2018-07-01 | 2019-08-20 | 1.1 | 1 | 1 |
| Akhuapada | 2018-01-01 | 2020-05-27 | 2.4 | 1 | 1 |
| Naraj | 2018-01-01 | 2020-05-27 | 2.4 | 1 | 1 |


### 2.2 CWC Observation Coverage

CWC water-level data confirms which calendar dates have real measurements.
Only days with at least 1 hourly CWC reading can produce valid training examples.

**Akhuapada:** 78 days with observations (2014-06-16 to 2014-09-26), 94.9% complete days (≥20 hourly readings), mean missingness 3.4%/day\n**Jenapur:** 673 days with observations (2014-06-16 to 2020-12-31), 77.9% complete days (≥20 hourly readings), mean missingness 11.4%/day\n

---

## 3. Flood Events Overlapping Observation Coverage

### 3.1 INDOFLOODS Events by Season

| Season | Events | % of Total |
|--------|--------|-----------|
| Monsoon (Jun–Oct) | 495 | 95.4% |
| Pre/Post-monsoon | 24 | 4.6% |
| **Total** | **519** | 100% |

### 3.2 Event Date Range

| Metric | Value |
|--------|-------|
| Earliest event | 1966-09-04 |
| Latest event | 2020-05-21 |
| Span | 53 years |
| Events with CWC overlap | ⏳ Pending CWC download completion |

---

## 4. Positive and Negative Label Validity

### 4.1 Positive Examples (flood_next_day = 1)

A positive label is assigned to day D if a **verified INDOFLOODS flood event** starts on day D+1
at station S, and **CWC water-level data exists for station S on day D**.

**Label formula:**
```
flood_next_day[D, S] = 1
  if  INDOFLOODS event at S with Start Date = D+1
  AND CWC water level reading exists at S on day D
  AND day D is NOT already within an ongoing flood event at S
```

Candidate positive examples (pre-CWC-overlap):
- Watershed scope (all 14 stations): up to 519 (one per event start, subject to CWC coverage)
- True Mahanadi (Naraj only): **1** (event 2018-07-23, needs CWC reading 2018-07-22)

### 4.2 Negative Examples (flood_next_day = 0)

> [!WARNING]
> **A date is NOT automatically a negative example.**
> Negative examples require ALL of the following:
> 1. CWC water-level reading confirmed at station S on day D
> 2. No INDOFLOODS flood event starts at S on day D+1
> 3. Day D is not within an ongoing flood event at S (excluding recession period)
> 4. Day D is within the INDOFLOODS monitoring window for station S
> 5. Day D−1 rainfall (IMD) is available

### 4.3 Exclusion Rules Applied

| Rule | Reason |
|------|--------|
| Exclude days outside INDOFLOODS station window | Cannot distinguish true negatives from monitoring gaps |
| Exclude days during active flood event | Station may still be recovering; flood_next_day is not 0 |
| Exclude days where CWC value is missing | No feature data; cannot construct example |
| Exclude days where IMD rainfall is missing | Rainfall feature unavailable |
| Exclude future data as features | Leakage prevention |

---

## 5. Missing Data Exclusions

| Station | Known Missing-Data Risk | Mitigation |
|---------|------------------------|-----------|
| Naraj (Mahanadi) | Record only 2018-01-01 to 2020-05-27 (2.4 years) | Very limited — only 1 event |
| Kashinagar | Record from 2014-01-01 — recent station | Use only 2014+ data |
| All stations | INDOFLOODS is a research dataset, not real-time | Treat record boundaries as hard cutoffs |

---

## 6. Future Information Prevention

Feature engineering rules to prevent leakage:

| Feature | Source | Available At T? | Rule |
|---------|--------|-----------------|------|
| Water level (daily max) | CWC | Yes (hourly, 24-hour lag) | Use day D reading for predicting D+1 |
| Antecedent rainfall 1-day | IMD | Yes (D−1 finalized by 09:00 IST D) | Use rain_D1 through rain_D10 |
| IMD same-day rainfall | IMD | ❌ No at 18:00 IST prediction time | EXCLUDED |
| INDOFLOODS precip variables | INDOFLOODS | ❌ No — event-integrated post-hoc | EXCLUDED entirely |
| Future water-level values | CWC | ❌ No | EXCLUDED |

---

## 7. Chronological Split Feasibility

Recommended split for watershed-adjacent scope:
- **Training:** events before 2015 (all stations)
- **Validation:** 2015–2017
- **Test:** 2018–2020

For true Mahanadi (Naraj) with 1 event (2018-07-23):
- Cannot perform any meaningful split with 1 positive example
- Naraj should be held out as a **qualitative case study**, not a test set
