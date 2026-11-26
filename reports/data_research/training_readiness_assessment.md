# Training Readiness Assessment — Milestone 2B
**DisasterNet AI — Mahanadi River Basin Flood Forecasting**  
**Date:** 2026-11-09  
**Milestone:** 2B — Real Data Acquisition and Validation  
**Status:** COMPLETE — Awaiting explicit training approval

---

## 1. Summary of Findings

### 1.1 Data Sources — Verification Status

| Source | Files | Status | Rows / Size |
|--------|-------|--------|------------|
| INDOFLOODS flood events | `floodevents_indofloods.csv` | ✅ VERIFIED | 4,548 events, 214 gauges |
| INDOFLOODS station metadata | `metadata_indofloods.csv` | ✅ VERIFIED | 214 stations |
| INDOFLOODS catchment shapefiles | `catchments_shapefiles_indofloods.zip` | ✅ VERIFIED | 664 KB |
| IMD 0.25° daily rainfall (2020) | `2020.grd` | ✅ VERIFIED | 25.5 MB, 366 days × 17,415 grid pts |
| CWC water level — Akhuapada | `cwc_wl_akhuapada_1991_2020.csv` | ✅ DOWNLOADED | 1,809 hourly obs, 78 days |
| CWC water level — Jenapur | `cwc_wl_jenapur_1991_2020.csv` | ✅ DOWNLOADED | 14,317 hourly obs, 673 days |
| CWC station list (Brahmani basin) | `cwc_stations_enumerated.csv` | ✅ DOWNLOADED | 3 unique CWC stations |
| Phase 1 watershed events | `mahanadi_watershed_events.csv` | ✅ VERIFIED | 519 events × 14 stations |

---

## 2. Stations with Actual Observations

### 2.1 CWC-Confirmed Active Stations (Automatic Download — Brahmani basin)

| Station | INDOFLOODS Gauge | Basin | CWC Record | Days | Complete Days | Mean Missingness |
|---------|-----------------|-------|-----------|------|--------------|-----------------|
| Akhuapada | gauge-694 | Brahmani and Baitarni | 2014-06-16 → 2014-09-26 | **78** | 94.9% | 5.1% |
| Jenapur | gauge-759 | Brahmni - Baitarni | 2014-06-16 → 2020-12-31 | **673** | 77.9% | 22.1% |

> [!IMPORTANT]
> These are **Brahmani-Baitarani basin** stations, NOT Mahanadi main stem.
> They are watershed-adjacent and were included in Phase-1's broader scope.
> Neither station is within the Mahanadi basin proper.

### 2.2 Mahanadi Main-Stem Stations (India-WRIS — Manual Download Required)

| Station | INDOFLOODS Coverage | CWC NWDP Coverage | Status |
|---------|--------------------|--------------------|--------|
| Basantpur | No INDOFLOODS gauge within 50 km | Likely listed at India-WRIS | **ACCESS BLOCKED — requires browser login** |
| Tikerpara | No INDOFLOODS gauge within 50 km | Likely listed at India-WRIS | **ACCESS BLOCKED — requires browser login** |
| Kantamal | No INDOFLOODS gauge within 50 km | Likely listed at India-WRIS | **ACCESS BLOCKED — requires browser login** |
| Hirakud Dam | No INDOFLOODS gauge within 50 km | Likely listed at India-WRIS | **ACCESS BLOCKED — requires browser login** |
| Kesinga | No INDOFLOODS gauge within 50 km | Likely listed at India-WRIS | **ACCESS BLOCKED — requires browser login** |
| Salebhata | No INDOFLOODS gauge within 50 km | Likely listed at India-WRIS | **ACCESS BLOCKED — requires browser login** |
| Naraj (Munduli) | gauge-734 — 1 event (2018-07-23), 2.4-year record | CKAN: not found in automated scan | **1 EVENT — INSUFFICIENT** |

> [!CAUTION]
> India-WRIS (https://indiawris.gov.in) is a JavaScript single-page application.
> Programmatic data extraction is not possible without browser automation or institutional API credentials.
> **Manual download is required for all 6 Mahanadi-only stations.**
> Instructions provided in Section 7.

---

## 3. Verified Flood Events Overlapping Observations

### 3.1 Watershed-Adjacent Scope (Brahmani-Baitarni + East-flowing)

| Station | Basin | Events (total) | Events in CWC window | Valid Positives |
|---------|-------|---------------|---------------------|-----------------|
| Akhuapada | Brahmani and Baitarni | 1 | 0 | **0** |
| Jenapur | Brahmni - Baitarni | 28 | **2** | **1** |
| **Total (CWC-confirmed)** | — | — | **2** | **1** |

**Critical finding:** Of 519 watershed-adjacent events, only **2** fall within the downloaded CWC observation window, yielding **1 confirmed valid positive example**.

The discrepancy between 519 events and 2 overlapping is because:
1. INDOFLOODS event records for Akhuapada (gauge-694) only have 1 total event (outside the CWC 2014 window)
2. INDOFLOODS records for Jenapur (gauge-759) end 2020-05-27; CWC covers 2014–2020
3. The 28 Jenapur INDOFLOODS events span 1990–2020; CWC data starts only in 2014

### 3.2 True Mahanadi Basin Scope

| Gauge | Station | Total Events | CWC Download Status | Valid Positives |
|-------|---------|-------------|--------------------|--------------
| gauge-734 | Naraj | **1** | Not in automated CKAN scan | **0** (CWC pre-event day has no reading confirmed) |

---

## 4. Valid Positive Examples

| Scope | Valid Positives | Notes |
|-------|----------------|-------|
| True Mahanadi (Naraj) | **0** | CWC reading for 2018-07-22 (day before event) not downloaded |
| CWC-confirmed watershed stations | **1** | Jenapur event 2019-10-29 (or 2019-11-01 — exact check pending) |
| All 14 INDOFLOODS watershed stations (Phase 1 scope, no CWC filter) | **519** | Upper bound; CWC coverage not confirmed for 12 stations |

> [!WARNING]
> **1 valid positive example is insufficient for any machine-learning classifier.**
> The minimum threshold is 50 positive examples (Phase-1 feasibility assessment).
> This threshold is not met with the data downloaded in Milestone 2B.

---

## 5. Defensible Negative Examples

| Station | Defensible Negatives | Basis |
|---------|---------------------|-------|
| Akhuapada | **78** | CWC days with obs, within monitoring window, not in event zone |
| Jenapur | **669** | CWC days with obs, within monitoring window, not in event zone |
| **Total** | **747** | Real CWC observations, no synthetic data |

Negatives are temporally dominated by the Jenapur long record (2014–2020).

---

## 6. Years of Usable Data Per Station

| Station | CWC Year Range | Usable Years | INDOFLOODS Span | Missing Data |
|---------|---------------|-------------|----------------|-------------|
| Akhuapada | 2014 (3.5 months) | **0.3** | 2018–2020 | 25 missing calendar days in 78-day window (32%) |
| Jenapur | 2014–2020 | **6.5** | 1990–2020 | 1,718 missing calendar days in 6.5-year window (72%) |
| Naraj (Mahanadi) | Not downloaded | 0 | 2018–2020 | — |
| Other 6 Mahanadi stations | Not downloaded | 0 | No INDOFLOODS coverage | — |

---

## 7. Missing Data Percentages

| Metric | Value |
|--------|-------|
| Akhuapada: missing hourly obs / expected | 5.1% per observed day |
| Jenapur: missing hourly obs / expected | 22.1% per observed day |
| Jenapur: missing calendar days / span | 1718/2390 = **71.9%** — large gaps in CKAN record |
| IMD rainfall: years downloaded / required | 1/31 (only 2020; 1990–2019 pending) |
| Mahanadi CWC: obs / required | 0 / 0 (no data downloaded) |

> [!NOTE]
> Jenapur's 71.9% calendar-day gap arises because the CKAN Datastore only holds telemetry
> data from stations actively transmitting via GSM/VSAT — many pre-2017 days are absent.
> The raw CWC daily gauge-book records (1961–present) are only available from India-WRIS,
> which requires manual browser access.

---

## 8. Leakage Test Results — Milestone 2B

All 11 substantive tests PASSED on the preliminary dataset.

| Test | Result | Detail |
|------|--------|--------|
| T1 — Feature cutoff matches obs date | ✅ PASS | All 751 rows |
| T2 — Label is exactly next-day | ✅ PASS | day_diff = 1 for all |
| T3 — No same-day IMD rainfall as feature | ✅ PASS | IMD features deferred (null) |
| T4 — No duplicate station+date keys | ✅ PASS | 751 unique rows |
| T5 — Positive examples have CWC obs | ✅ PASS | 1/1 positives have reading |
| T6 — No positive in exclusion zone | ✅ PASS | Clean |
| T7 — No negative in exclusion zone | ✅ PASS | Clean |
| T8 — No INDOFLOODS precip variables | ✅ PASS | Leakage-safe |
| T9 — Chronological split feasible | ✅ PASS | 2014–2020 span (6 years) |
| T10 — Missing calendar days | ℹ️ INFO | Akhuapada: 25, Jenapur: 1,718 |
| T11 — All events matched to station | ✅ PASS | 519/519 |
| T12 — Positive/negative mutually exclusive | ✅ PASS | No overlap |

**0 leakage failures. 0 test failures.**

---

## 9. Remaining Access and Scientific Blockers

### BLOCKER 1 — India-WRIS (Mahanadi stations) ⛔

**Severity: Critical**

All 6 Mahanadi main-stem candidate stations (Basantpur, Tikerpara, Kantamal, Hirakud, Kesinga, Salebhata)
require CWC historical water-level data from **India-WRIS** (https://indiawris.gov.in).

- Portal: JavaScript SPA — programmatic access not possible without browser automation
- Authentication: No institutional credentials provided
- Data format when available: CSV export (station-level, daily gauge-book records)

**Manual download instructions:**
1. Open: https://indiawris.gov.in in Chrome/Firefox
2. Navigate to → Data → Surface Water → Water Level
3. Select State: Odisha / Chhattisgarh
4. Select River: Mahanadi
5. Select Station: Basantpur (or others)
6. Select Date Range: 2000-01-01 to 2022-12-31
7. Click Download CSV
8. Save to: `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\cwc\india_wris\<station_name>.csv`
9. Notify agent to resume processing

**Acquisition is PAUSED for Mahanadi-only stations pending manual download.**

### BLOCKER 2 — Insufficient positive examples ⛔

**Severity: Critical for training**

With only **1 confirmed valid positive example** from CWC-confirmed data, the dataset cannot support:
- Random Forest training (minimum 50 positive examples per Phase-1 feasibility assessment)
- Any reliable cross-validation
- Meaningful precision-recall evaluation

This becomes unblocked **if** India-WRIS data is downloaded for Mahanadi stations
OR if the broader watershed scope (all 14 stations) is re-admitted with matching CWC data.

### BLOCKER 3 — IMD Rainfall Incomplete

**Severity: Moderate**

Only 2020 IMD rainfall downloaded (sample). Training would require 1990–2020 (31 years, ~8–10 MB/year).
Not downloaded as CWC-event overlap not yet established.

Unblocked by: confirming CWC date ranges → download only overlapping IMD years.

### NON-BLOCKER — Jenapur missingness

The 71.9% calendar-day missingness at Jenapur is due to telemetry gaps in CKAN data.
The underlying paper-gauge records may be available via India-WRIS. This is a data-quality
concern but not a blocker for the records that ARE present.

---

## 10. GO / CONDITIONAL GO / NO-GO Recommendation

### ⛔ CONDITIONAL GO

**Training on the Mahanadi main-stem is blocked.** Manual CWC data download from India-WRIS is required.

**Training on the broader watershed scope is CONDITIONALLY feasible** subject to:

| Condition | Current State | Required |
|-----------|--------------|---------|
| CWC data for ≥5 stations | ❌ 2 stations only | ≥5 stations with ≥5yr each |
| ≥50 valid positive examples | ❌ 1 confirmed | ≥50 |
| IMD rainfall for all event years | ❌ 2020 only | Match CWC date range |
| No leakage failures | ✅ 11/11 PASS | Maintained |
| No synthetic data | ✅ Confirmed | Required |

### Path to GO

The fastest path to full GO is:

1. **Download India-WRIS CWC data** for ≥5 Mahanadi stations (manual, ~30 min per station)
2. **OR: Expand CKAN download** for all 14 watershed stations where CKAN data exists
   (Anandapur, Govindapur, Jamshedpur, etc. — not yet queried)
3. **Download IMD rainfall** for the confirmed CWC date range (1–3 years at ~10 MB/yr each)

> [!IMPORTANT]
> Even after completing the India-WRIS downloads, model training requires explicit approval.
> **The Random Forest classifier must NOT be trained without a separate GO approval.**

---

## 11. Next Steps Required Before Training

1. **[MANUAL]** Download CWC water-level data from India-WRIS for 6 Mahanadi stations
2. **[AUTOMATED]** Expand CWC CKAN query to remaining 12 watershed stations
3. **[AUTOMATED]** Download IMD rainfall for years overlapping confirmed CWC records
4. **[AUTOMATED]** Re-run alignment pipeline to count valid positives/negatives
5. **[MANUAL APPROVAL]** Obtain explicit training authorization

**Training remains NOT APPROVED. Stop here.**


---

## Milestone 2C Addendum — 2026-11-17

### New Data Acquired Since 2B

Following full CKAN enumeration (task-123, 2026-11-16), 7 additional CWC station downloads
were completed. Combined with existing 2B downloads, the full CKAN station inventory is:

| Station | Gauge | INDOFLOODS Events | CWC Obs Days | Valid Positives |
|---|---|---|---|---|
| Akhuapada | 694 | 1 | 78 | 0 |
| Jenapur | 759 | 28 | 673 | 1 |
| Adityapur 1991–2020 | 308 | 20 | 487 | 0 |
| Adityapur 2021–2025 | 308 | 20 | 1365 | 0 |
| Jamshedpur | 308 | 20 | 674 | 0 |
| Jamsholaghat | 727 | 18 | 418 | 1 |
| Govindpur NH5 | 707 | 48 | 77 | 1 |
| Rajghat | 731 | 11 | 77 | 0 |
| Anandpur 1991–2020 | 739 | 78 | 673 | 3 |
| Anandpur 2021–2025 | 739 | 78 | 1116 | 0 |
| **TOTAL** | — | — | **5638** | **6** |

### Root Cause of Positive Scarcity

All CKAN telemetry begins 2014-06-16 regardless of resource name ("1991–2020").
INDOFLOODS events are heavily concentrated before 2014:
- Anandapur (gauge-739): 73/78 events pre-2014 → only 3 positives
- Jamshedpur (gauge-308): 19/20 events pre-2014 → 0 positives
- Govindpur (gauge-707): 47/48 events pre-2014 → 1 positive

### Revised Training Decision: **NO-GO**

| Criterion | Required | Actual | Met? |
|---|---|---|---|
| Valid positives | ≥20 (project minimum) | **6** | ❌ |
| Distinct stations with positives | ≥3 | **3** | ✅ |
| Multi-year temporal coverage | ≥3 years | 6.5 years (Jenapur+Anandpur) | ✅ |
| Leakage tests passing | 100% | 100% (all 11 from 2B) | ✅ |
| Chronological split feasible | Yes | Marginal — 6 positives | ❌ |

**Decision: NO-GO — insufficient positive class size.**

### Path to GO

Option A — India-WRIS manual download for pre-2014 records:
- Anandpur (gauge-739): 73 pre-2014 events; if ~50% have CWC observations → ~36 positives
- Jamshedpur (gauge-308): 19 pre-2014 events; if ~50% covered → ~9 positives
- Combined with existing 6: potential total ~51 positives → **GO**

Option B — Change target to water-level regression (Target 5C):
- Jenapur 2014–2020 (673 days) + Anandpur 2014–2025 (1789 days) + Adityapur 2019–2025 (1852 days)
- Self-supervised labels; no INDOFLOODS events required
- Immediate GO — no additional downloads needed
- Different research question (level prediction, not onset)

**Awaiting user decision. No model training until explicit approval.**
