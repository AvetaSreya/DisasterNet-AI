# Milestone 2C Recommendation Report
**DisasterNet AI — Task 6: Evidence-Based Recommendation**  
**Date:** 2026-11-16  
**Author:** Automated analysis — Senior Hydrological Data Engineering perspective

---

## 1. What Was Actually Investigated

### 1.1 INDOFLOODS Coverage (all 214 gauges, all events)

The complete INDOFLOODS database was inspected. Key facts:

| Basin | Open Gauges | Total Events | Record Span |
|-------|------------|-------------|------------|
| Cauvery | 15 | 788 | 1971–2019 |
| Krishna | 30 | 674 | 1965–2020 |
| West-flowing (Tadri–Kanyakumari) | 32 | 1,172 | 1971–2020 |
| Godavari | 14 | 547 | 1965–2020 |
| Tapi | 7 | 436 | 1973–2019 |
| Ganga–Brahmaputra–Meghna | 13 | 215 | 2010–2020 |
| **East-flowing (MH–Pennar)** | **4** | **190** | **1990–2020** |
| **Brahmni–Baitarni** | **3** | **107** | **1972–2018** |
| Narmada | 5 | 105 | 1972–2019 |
| **Subarnarekha + Subernarekha** | **4** | **97** | **1973–2020** |
| Mahanadi | 1 | 1 | 2018 |

### 1.2 CKAN Telemetry Coverage Reality

The NWDP CKAN Datastore holds **automated telemetry data only** — not the historical gauge-book record. After probing all resources:

| CKAN Resource | Stations Available | INDOFLOODS Match |
|--------------|-------------------|-----------------|
| Brahmani–Baitarni WL 1991–2020 | Akhuapada, Altuma | Akhuapada = gauge-694 (1 event) |
| Brahmani–Baitarni WL 2021–2025 | Akhuapada only | Same |
| Subernarekha WL 1991–2020 | Adityapur | ≈ Jamshedpur gauge-308 (20 events, 4.8 km) |
| Subernarekha WL 2021–2025 | Enumeration in progress | — |
| Discharge Odisha 1970–2025 | Champua_1 | No INDOFLOODS match confirmed |

**The CKAN API covers only 2–3 stations across the entire Odisha/Jharkhand region.**  
The 11 remaining watershed stations require India-WRIS manual download.

### 1.3 Data Currently in Hand

| Station | Gauge | Events | CWC Downloaded | Valid Positives |
|---------|-------|--------|---------------|----------------|
| Akhuapada | 694 | 1 | ✅ 1,809 rows | 0 |
| Jenapur | 759 | 28 | ✅ 14,317 rows | 1 |
| Adityapur 1991–2020 | 308 | 20 | ✅ 10,210 rows | 0 (pre-2019 events) |
| **Jamshedpur** (direct match) | 308 | 20 | ✅ 14,695 rows | 0 (all events pre-2014) |
| **Jamsholaghat** | 727 | 18 | ✅ 9,433 rows | **1** |
| **Govindpur NH5** | 707 | 48 | ✅ 1,104 rows | **1** |
| Rajghat | 731 | 11 | ✅ 1,730 rows | 0 |
| **Anandpur 1991–2020** (=Anandapur) | 739 | 78 | ✅ 13,614 rows | **3** |
| Anandpur 2021–2025 | 739 | 78 | ✅ 9,940 rows | 0 (post-event) |
| Adityapur 2021–2025 | 308 | 20 | ✅ 31,202 rows | 0 (post-event) |
| **TOTAL** | — | — | **10 files, 112k rows** | **6** |

---

## 2. Path 1 — Retain Mahanadi

**Current state:** 1 INDOFLOODS event (Naraj, 2018-07-23). 0 CKAN water-level observations on Mahanadi main stem.

**What would change this:**
- Manual India-WRIS download for 6 stations (Basantpur, Tikerpara, Kantamal, Hirakud, Kesinga, Salebhata)
- Each station is estimated to have 10–30 years of daily gauge-book records (~3,650–10,950 observation-days)
- CWC published records suggest all 6 have records from c. 1970–present
- INDOFLOODS event count on Mahanadi main stem is severely limited (1 gauge, 1 event)

**Fundamental problem:**  
Even with full CWC water-level downloads, the **label source (INDOFLOODS)** provides only **1 flood event on the Mahanadi main stem**. Labels cannot be invented. Without additional flood event records (e.g., from CWC flood bulletins, Odisha SDMA reports, or a richer flood database), the positive class is irreparably small.

> [!CAUTION]
> The Mahanadi main-stem path produces at most **1 valid positive example** regardless of how much  
> CWC water-level data is downloaded. This is a label shortage, not an observation shortage.

**Verdict:** Retain Mahanadi ONLY as a qualitative case study / hold-out station.  
Cannot support classifier training without an independent flood event database.

---

## 3. Path 2 — Expand to a Scientifically Justified Basin

### 3.1 Candidate Basin Evaluation

#### Brahmani–Baitarani (Anandapur, Jenapur, Akhuapada)

**Confirmed download results (2026-11-17):**

| Metric | Value |
|--------|-------|
| INDOFLOODS events | 107 (Anandapur 78, Jenapur 28, Akhuapada 1) |
| CWC downloaded | Anandpur 1991–2020 (13,614 rows, 673 days), Anandpur 2021–2025 (9,940 rows, 1116 days), Jenapur (14,317 rows, 673 days) |
| Valid positives currently | **4** (3 from Anandpur 1991–2020, 1 from Jenapur) |
| Defensible negatives | 1,328 (Anandpur 1991–2020: 659, Jenapur: 669) |
| Anandpur events in CKAN window | **5 of 78** (all events 2014–2017; 73 events are pre-2014) |

> [!CAUTION]
> CKAN telemetry starts 2014-06-16. Anandapur has **73/78 events before 2014** — these cannot
> produce positives from CKAN data. India-WRIS manual download is required for pre-2014 gauge records.

#### Subarnarekha (Jamshedpur/Adityapur, Govindapur, Jamsholaghat)

| Metric | Value |
|--------|-------|
| INDOFLOODS events | 97 (Govindapur 48, Jamshedpur 20, Jamsholaghat 18, Rajghat 11) |
| CWC CKAN match | Adityapur ≈ Jamshedpur (4.8 km, same river) — downloading |
| Govindapur CWC | **Not in CKAN** — India-WRIS only |
| Jamshedpur event span | 1973–2017 (44 years) |
| Govindapur event span | 1994–2018 (24 years) |

**Confirmed download results (2026-11-17):**

> [!IMPORTANT]
> **Critical finding: ALL CKAN telemetry starts 2014-06-16**, not 1991. The resource name "1991–2020"
> refers to the authorised record period, not actual data availability. INDOFLOODS events before 2014
> produce zero positives from CKAN.

| Station | CWC CKAN Rows | Obs Days | Events in Window | Valid Positives |
|---------|------|---|---|---|
| Jamshedpur (1991–2020) | 14,695 | 674 | 1 (2017-07-26) | **0** (D−1 not observed) |
| Jamsholaghat (1991–2020) | 9,433 | 418 | 1 (2019-10-26) | **1** |
| Govindpur NH5 (1991–2020) | 1,104 | 77 | 1 (2014-08-05) | **1** |
| Rajghat (1991–2020) | 1,730 | 77 | 0 | 0 |
| Adityapur 1991–2020 | 10,210 | 487 | 0 | 0 |
| Adityapur 2021–2025 | 31,202 | 1,365 | 0 | 0 |

**All Subarnarekha CKAN: 2 valid positives from 6 files** — well below any training threshold.

#### East-flowing Rivers (Srikakulam, Kashinagar, Purushottampur, Gunupur)

| Metric | Value |
|--------|-------|
| INDOFLOODS events | 190 |
| CWC CKAN match | NONE — no dedicated CKAN WL resource |
| India-WRIS | Required for all 4 |
| Combined potential positives | Up to ~150 if full CWC obtained |

#### Godavari/Jagdalpur (Chhattisgarh)

| Metric | Value |
|--------|-------|
| Events | 123 |
| CWC CKAN | NONE |
| India-WRIS | Required |
| Scientific scope | Godavari basin — different monsoon regime |

### 3.2 Multi-Station Pooled Approach

If pooling across scientifically compatible stations:

| Pool | Stations | Total Events | Basin Coherence |
|------|----------|-------------|----------------|
| Brahmani–Baitarani only | Anandapur, Jenapur | 106 | HIGH — same hydrological unit |
| Subarnarekha only | Govindapur, Jamshedpur, Jamsholaghat | 86 | HIGH — same river system |
| East-flowing rivers | Srikakulam, Kashinagar, Purushottampur, Gunupur | 190 | MODERATE — same physiographic zone |
| All Odisha east-coast | Above three pools | 383 | LOW — multiple basins, rainfall correlation varies |

> [!IMPORTANT]
> Pooling across basins introduces confounders (different flood regimes, lag times, monsoon patterns).  
> Pooling within a single hydrological unit (e.g., Brahmani–Baitarani) is scientifically defensible  
> and standard practice in regional flood-forecasting research.

---

## 4. Path 3 — Change Forecasting Target

Refer to the full forecasting target analysis (Section 5 below).

The most promising target change is:
- **Daily flood-occurrence classification** (not onset-only), which dramatically expands the positive label pool
- **Water-level regression**, which eliminates the binary label problem but changes the research question

---

## 5. Forecasting Target Alternatives (Task 4)

### 5A. Daily Next-Calendar-Day Flood-Onset Classification *(current target)*

**Definition:** Binary label = 1 if a new INDOFLOODS flood event starts on day D+1.

| Dimension | Assessment |
|-----------|-----------|
| Required observations | CWC water level on day D for each candidate station |
| Required labels | INDOFLOODS event Start Date |
| Available data | 1 confirmed positive (Jenapur 2014–2020) |
| Minimum meaningful | ≥50 positives recommended (project planning, not statistical law — see note) |
| Scientific advantages | Most operationally relevant — predicts start of new event |
| Scientific limitations | ±24h boundary uncertainty; rare event class; INDOFLOODS coverage is sparse |

> [!NOTE]
> The 50-event threshold is a **project planning heuristic**, not a universal statistical requirement.
> Random Forest can technically learn from smaller datasets, but reliable precision-recall estimation
> and meaningful cross-validation require sufficient representation of the minority class.
> With 10–20 positives, over-fitting to the training set is very likely and test-set estimates will
> have confidence intervals spanning the full [0,1] range. The threshold is therefore scientifically
> motivated, not arbitrary.

### 5B. Daily Flood-Occurrence Classification

**Definition:** Binary label = 1 for any day that falls within an INDOFLOODS flood event (Start to End).

| Dimension | Assessment |
|-----------|-----------|
| Required observations | CWC water level on day D |
| Required labels | INDOFLOODS event Start and End Dates |
| Available positive days | All days within event windows (avg duration 2.3 days → 519 events × 2.3 ≈ 1,194 total positive days) |
| Positive days in Jenapur window | Approximately 2 × 2 events = ~4–6 days |
| Scientific advantages | Much larger positive class; more stable cross-validation |
| Scientific limitations | Does not distinguish onset from continuation; not operationally distinct day-to-day |

### 5C. River Water-Level Regression

**Definition:** Predict next-day maximum water-level (m) from current-day observations and antecedent rainfall.

| Dimension | Assessment |
|-----------|-----------|
| Required observations | CWC hourly water level (all days, not just events) |
| Required labels | CWC water level on day D+1 (self-supervised — no INDOFLOODS needed) |
| Available data | Jenapur: 673 days; Akhuapada: 78 days; Adityapur: TBD |
| Minimum meaningful | ≥2 years continuous daily record recommended |
| Scientific advantages | Label is directly observed; no event database needed; well-studied ML task |
| Scientific limitations | Different research question (level not onset); harder to operationalize into alert |

### 5D. Multi-Station Pooled Flood-Onset Classification

**Definition:** Same as 5A but training data pooled across all stations in a basin or region.

| Dimension | Assessment |
|-----------|-----------|
| Required observations | CWC for ≥3 stations in same basin |
| Required labels | INDOFLOODS events aligned to each station |
| Available data | Currently 2 stations with CWC (1 positive between them) |
| With India-WRIS | Potential for 5–8 stations, 50–200 positives |
| Scientific advantages | Shared parameters across stations — more efficient use of scarce data |
| Scientific limitations | Basin coherence assumption required; heterogeneous station quality |

---

## 6. Final Recommendation

### Primary Recommendation: **Path 2B + India-WRIS for pre-2014 records**

**Expand to Brahmani–Baitarani / Subarnarekha as a combined pilot basin**, with India-WRIS as the essential next step.

**Confirmed situation after full CKAN download:**

- **Total CKAN valid positives: 6** (Anandpur: 3, Jenapur: 1, Jamsholaghat: 1, Govindpur: 1)
- **Total CKAN obs days: 5,638** across 10 station-files
- **Root cause of scarcity:** CKAN telemetry starts 2014-06-16; 85–90% of INDOFLOODS events predate this

**What India-WRIS unlocks:**
- Anandapur pre-2014 CWC records → up to 73 more event-windows
  - If 50% have complete D−1 observations: **~36 additional positives**
  - Combined total: **~42 positives** — approaching training threshold
- Jamshedpur / Govindpur pre-2014 → potentially 15–20 more positives
- Realistic achievable total with India-WRIS: **50–70 positives**

**Contingency — Target 5C (Water-Level Regression):**
If India-WRIS download is delayed, switch primary ML target to next-day water-level regression:
- Anandpur 2014–2025 combined: ~1,789 obs days
- Adityapur 2019–2025: ~1,852 obs days
- Jenapur 2014–2020: ~673 obs days
- **Total: ~4,314 obs days** — ample for regression without any INDOFLOODS events

### Do NOT:
- Pool across basins with different flood regimes (e.g., Godavari + Subarnarekha)
- Invent flood event labels for negative-class construction
- Train on fewer than 20 confirmed positive examples without explicit acknowledgement of the limitation
- Silently change the pilot from Mahanadi without user approval

---

## 7. Recommended Immediate Actions

| Priority | Action | Effort | Unlocks |
|----------|--------|--------|---------|
| **P1** | Download Anandapur pre-2014 records from India-WRIS | 30 min manual | ~36 more positives → ~40 total |
| **P1** | Download Jamshedpur pre-2014 records from India-WRIS | 20 min manual | ~9 more positives |
| **P2** | Download IMD 2014–2020 rainfall (7 years, ~70 MB) | Automated | Rainfall features for existing station-days |
| **P3** | Download Govindpur/Jamsholaghat pre-2014 from India-WRIS | 40 min manual | 10–20 more positives |
| **P4** | Revisit Mahanadi via India-WRIS (qualitative only) | 60 min manual | No positives expected |

> [!NOTE]
> CKAN alone yields **6 valid positives** across 10 station-files (5,638 obs days). This is insufficient
> for classifier training. India-WRIS pre-2014 records are the critical unlocker.
> If India-WRIS cannot proceed within 2 weeks, switch to water-level regression (Target 5C):
> Anandpur 2014–2025 + Adityapur 2019–2025 + Jenapur 2014–2020 = **~4,314 obs days** — ample for regression.

**Stop here. Do not train any model. Awaiting explicit approval to change forecasting scope.**
