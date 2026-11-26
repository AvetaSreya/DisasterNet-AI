# Milestone 2D — Anomaly Audit: Anandpur 944.51 m
**Date:** 2026-11-23 | **Task 5 — Suspicious Observation Investigation**
**Station:** Anandpur | **File:** `cwc_wl_anandpur_baitarani_2021_2025.csv`
**Gauge:** INDOFLOODS-gauge-739 | **River:** Baitarani | **Basin:** Brahmani and Baitarni

---

## 1. Source Row

| Field | Value |
|-------|-------|
| File | `cwc_wl_anandpur_baitarani_2021_2025.csv` |
| Sorted row index | 19,663 (of 19,940 total rows) |
| `Data Acquisition Time` | `17-05-2025 18:30` |
| `River Water Level Telemetry Hourly (meter)` | `944.51` |
| Parsed timestamp | 2025-05-17 18:30:00 IST |
| Parsed WL | 944.51 m |

---

## 2. Context Observations (±5 rows)

| Timestamp | WL (m) |
|-----------|--------|
| 2025-05-17 13:30 | 32.50 |
| 2025-05-17 14:30 | 32.50 |
| 2025-05-17 15:30 | 32.50 |
| 2025-05-17 16:30 | 32.51 |
| 2025-05-17 17:30 | 32.51 |
| **2025-05-17 18:30** | **944.51** ← spike |
| 2025-05-17 19:30 | 32.51 |
| 2025-05-17 20:00 | 32.50 |
| 2025-05-17 20:30 | 32.51 |
| 2025-05-17 21:30 | 32.51 |
| 2025-05-17 22:30 | 32.50 |

The spike is **isolated to a single reading** (18:30 IST) sandwiched between consistent readings of 32.50–32.51 m throughout the entire day. All 25 other readings on 2025-05-17 are in the range 32.50–32.51 m.

---

## 3. Station Physical Context

| Reference | Value |
|-----------|-------|
| Gauge datum region | Anandpur, Odisha (Baitarani river) |
| INDOFLOODS danger level (gauge-739) | **38.36 m** |
| INDOFLOODS warning level | **37.44 m** |
| Observed WL max in 1991-2020 file | **43.75 m** (plausible — highest flood event) |
| INDOFLOODS historical peak flood level (all events) | **40.92 m** |
| Bankfull stage (estimated) | ≈ 38–44 m (gauge datum) |
| Physically plausible WL range | 32–45 m |

---

## 4. Physical Plausibility Analysis

**944.51 m is physically impossible** for the Baitarani river at Anandpur:

- The highest recorded flood level in 50+ years of INDOFLOODS events is 40.92 m.
- The danger level (threshold for extreme flooding) is 38.36 m.
- A reading of 944.51 m would imply the river surface is **~906 m above** the highest ever measured flood level — equivalent to a 3,000-foot column of water above the gauge bank. This is not physically possible.
- May 2025 is **pre-monsoon** (dry season in Odisha). The surrounding readings of 32.50 m are consistent with low baseflow conditions.

---

## 5. Likely Error Mechanism Analysis

| Hypothesis | Value | Plausible? |
|-----------|-------|-----------|
| Sensor hardware glitch / bit-flip | Isolated single reading | ✅ Most likely |
| Decimal point misplacement (/100) | 9.4451 m | Unlikely — below gauge datum range |
| Decimal point misplacement (/10) | 94.451 m | Not plausible (above Himalayan river ranges) |
| Encoding error (extra digit) | 32.51 → 9**44**.51? | Possible string concatenation artefact |
| Transcription error | Unknown | Cannot verify from CKAN data alone |
| Genuine reading | 944.51 m = physical level | ❌ Physically impossible |

The most likely explanation is a **transient sensor hardware glitch** (bit-flip in the ADC or telemetry transmission) that produced a spurious output value for one polling cycle. The immediate surrounding readings are stable and self-consistent.

The pattern `9` + `44.51` could also represent a string concatenation artefact where the previous hour's value (`32.51`) was prefixed with an erroneous character sequence — but this is speculative without access to the raw telemetry protocol.

---

## 6. Additional Anomaly: Adityapur 2021-2025

During the quality audit, **a second and far more serious data quality problem** was discovered in `cwc_wl_adityapur_subarnarekha_2021_2025.csv`:

| Metric | Value |
|--------|-------|
| WL minimum | 125.29 m |
| WL maximum | 1,234.58 m |
| Spikes above mean + 10σ | **34** |
| Consecutive-hour jumps > 5 m | **9,768** (49% of all consecutive pairs) |
| Median WL | ~33.8 m (station label field) |

This file has **systemic data integrity failure** — nearly half of all consecutive reading pairs show jumps > 5 m, and 34 readings are extreme statistical outliers. The WL values in the range 125–1,234 m are physically implausible for a river-level sensor on the Subarnarekha. This may reflect:
- Incorrect units (mm instead of m? But 125,290 mm = 125 m — still implausible)
- Sensor misconfiguration or replacement with incompatible instrument
- Corrupt export from CKAN database

This file is **not usable for water-level regression** regardless of station identity status.

---

## 7. Classification

### Anandpur 944.51 m reading (2025-05-17 18:30):
**Classification: LIKELY_ERROR**

**Evidence summary:**
- Single isolated spike in a day of 25 stable readings at 32.50–32.51 m.
- Pre-monsoon period (May) — no plausible hydrological cause.
- Value (944.51 m) is 906 m above the maximum credible flood level.
- Adjacent readings show no approach or recession — not a physical event.
- Consistent with transient sensor glitch or telemetry bit-flip.

### Adityapur 2021-2025 WL anomalies (systemic):
**Classification: LIKELY_ERROR (systemic)**

---

## 8. Action Required

> [!IMPORTANT] The original source files must **not** be modified or deleted (project restriction).

For the regression feasibility dataset specification (Task 3):
- **Anandpur 2021-2025**: Flag and exclude the single row `2025-05-17 18:30` (WL = 944.51 m) from daily aggregation. The daily maximum for 2025-05-17 should be computed from the remaining 25 readings (max = 32.51 m).
- **Adityapur 2021-2025**: Exclude the entire file from regression training and evaluation due to systemic data quality failure.
- **Adityapur 1991-2020**: Exclude from regression (also REJECTED station identity).

The exclusions must be documented in all dataset specifications and not applied silently.
