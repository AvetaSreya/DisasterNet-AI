# Milestone 2D — CWC Water-Level Quality Report
**Date:** 2026-11-23 | **Role:** Senior hydrological data engineer and ML research auditor
**Status:** Feasibility investigation only. No model training.

---

## 1. Overview

Ten CWC water-level CSV files were inspected from actual source records. All files share the
timestamp column `"Data Acquisition Time"` (format `DD-MM-YYYY HH:MM`) and water-level column
`"River Water Level Telemetry Hourly (meter)"`. All observations are in **metres above gauge datum**
(station-specific — not a shared horizontal datum).

---

## 2. Station Summary

| Station | Gauge | Match | River | Basin | State | Rows | Obs dates | Calendar span | Coverage |
|---------|-------|-------|-------|-------|-------|------|-----------|---------------|----------|
| Anandpur (1991-2020) | 739 | PROBABLE | Baitarani | Brahmani & Baitarni | Odisha | 13,614 | 673 | 2391 d | 28.1% |
| Anandpur (2021-2025) | 739 | PROBABLE | Baitarani | Brahmani & Baitarni | Odisha | 19,940 | 1,116 | 1824 d | 61.2% |
| Jamsholaghat | 727 | CONFIRMED | Subarnarekha | Subernarekha | Odisha | 9,433 | 418 | 2101 d | 19.9% |
| Jenapur | 759 | PROBABLE | Brahmani | Brahmani & Baitarni | Odisha | 14,317 | 673 | 2391 d | 28.1% |
| Jamshedpur | 308 | CONFIRMED | Subarnarekha | Subernarekha | Jharkhand | 14,695 | 674 | 2391 d | 28.2% |
| Akhuapada | 694 | PROBABLE | Baitarani | Brahmani & Baitarni | Odisha | 1,809 | 78 | 103 d | 75.7% |
| Rajghat | 731 | CONFIRMED | Subarnarekha | Subernarekha | Odisha | 1,730 | 77 | 103 d | 74.8% |
| Govindpur | 707 | UNRESOLVED | Burhabalang* | Subernarekha | Odisha | 1,104 | 77 | 103 d | 74.8% |
| Adityapur (1991-2020) | — | REJECTED | Subarnarekha | Subernarekha | Jharkhand | 10,210 | 487 | 569 d | 85.6% |
| Adityapur (2021-2025) | — | REJECTED | Subarnarekha | Subernarekha | Jharkhand | 31,202 | 1,365 | 1824 d | 74.8% |

*River name discrepancy: CWC field says Burhabalang but CWC basin field says Subernarekha — internal inconsistency.

---

## 3. Timestamp Quality

**All 10 files: 0 NaT timestamps, 0 duplicate timestamps.** This is a strong quality indicator.

The CWC CKAN portal exports clean timestamp records. The `Data Acquisition Time` column uses
IST (India Standard Time, UTC+5:30) based on the `:30` minute suffix pattern observed across
all files (readings at HH:30 for most stations). **Timezone is not stated in the metadata** —
IST is inferred from operational context and the `:30` offset convention used by CWC telemetry.

**Interval statistics:**

| Station | Median interval | Min interval | Max gap | % Hourly (50–70 min) | Day-scale gaps |
|---------|----------------|-------------|---------|---------------------|---------------|
| Anandpur 1991-2020 | 60 min | 30 min | 38,118 h (1,588 d) | 94.0% | 33 |
| Anandpur 2021-2025 | 60 min | 8 min | 5,960 h (248 d) | 91.7% | 130 |
| Jamsholaghat | 60 min | 30 min | 38,118 h | 98.9% | 22 |
| Jenapur | 60 min | 30 min | 38,118 h | 97.4% | 43 |
| Jamshedpur | 60 min | 30 min | 38,118 h | 97.0% | 33 |
| Akhuapada | 60 min | 60 min | 337 h (14 d) | 98.5% | 5 |
| Rajghat | 60 min | 60 min | 337 h (14 d) | 97.3% | 6 |
| Govindpur | 60 min | 60 min | 493 h (21 d) | 90.4% | 5 |
| Adityapur 1991-2020 | 60 min | 30 min | 507 h (21 d) | 98.1% | 23 |
| Adityapur 2021-2025 | 60 min | 9 min | 3,815 h (159 d) | 69.6% | 81 |

> [!NOTE] The 38,118 h (≈1,588 day) maximum gap in Anandpur 1991-2020, Jamsholaghat, Jenapur and Jamshedpur is the same value — this corresponds to the gap between the first observation period (2014 monsoon) and the resumption of continuous telemetry in 2019–2020. These four stations were active only during monsoon seasons in the CKAN coverage period.

---

## 4. Water-Level Quality

### Zero values
Several stations record WL = 0.0 m. For Anandpur (gauge datum ~32 m above mean sea level), a reading of 0.0 m would imply the sensor is 32 m below river bottom — physically impossible. These are likely **sensor-offline or no-signal codes**, not measured dry-channel readings.

| Station | WL min (m) | Zeros count | Likely meaning |
|---------|-----------|------------|---------------|
| Anandpur 1991-2020 | 0.0 | present | Sensor offline/no-signal |
| Jamshedpur | 0.0 | present | Sensor offline/no-signal |
| Jamsholaghat | 0.64 | 0 | No zeros — clean lower bound |
| Jenapur | 0.04 | 0 | Near-zero plausible (low gauge datum) |
| Rajghat | 0.76 | 0 | Clean |
| Akhuapada | 15.55 | 0 | Elevated gauge datum — plausible |

> [!WARNING] Zero WL values in Anandpur and Jamshedpur must be treated as missing or sensor-fault readings and **excluded from daily aggregation and regression pairs**. They are not genuine water-level measurements.

### Large consecutive steps (within-hour jumps > 5 m)
These indicate either genuine flood pulses or sensor faults:

| Station | Large steps (>5 m in 1 h) | Assessment |
|---------|--------------------------|------------|
| Adityapur 2021-2025 | **9,768** | CRITICAL — predominant pattern; this file has systemic data quality problems |
| Adityapur 1991-2020 | 7 | Minor; probably isolated events |
| Anandpur 2021-2025 | 11 | Includes 1 confirmed spike (944.51 m); others warrant investigation |
| Anandpur 1991-2020 | 7 | Genuine flood pulse transitions (WL rises 5+ m during monsoon events) |
| Jamshedpur | 5 | Plausible large events |
| Others | ≤ 5 | Acceptable |

### Adityapur 2021-2025 — critical data quality problem
- WL range: **125.29 – 1,234.58 m** (a 1,109 m range)
- **34 spikes above mean + 10σ**
- **9,768 consecutive-hour jumps > 5 m**
- Mean: 174.15 m with std: 85.7 m

This file has **systemic data quality problems** inconsistent with a physical water-level sensor on the Subarnarekha river. The Subarnarekha at Adityapur is a low-gradient river; the observed WL range of >1,000 m is physically impossible. This file must be treated as **unreliable for WL regression** and excluded from all feature engineering until the data provenance is independently verified.

> [!CAUTION] The Adityapur 2021-2025 file should NOT be used for regression training or evaluation. The 1991-2020 file (WL range 0–624 m) also has 7 large steps and should be used with caution.

---

## 5. Fixed-Time Observation Coverage

The most consistent fixed reading time across all usable stations is **08:30 IST**:

| Station | 06:00 | 08:30 | 17:30 | 23:30 |
|---------|-------|-------|-------|-------|
| Anandpur 1991-2020 | 2.8% | **86.8%** | 82.5% | 78.5% |
| Anandpur 2021-2025 | 26.1% | 31.4% | **53.4%** | 48.5% |
| Jamsholaghat | 4.5% | **89.5%** | 89.2% | 89.5% |
| Jenapur | 2.8% | **88.7%** | 83.8% | 85.7% |
| Jamshedpur | 13.4% | 78.9% | **79.4%** | 77.9% |
| Akhuapada | 0.0% | 96.2% | **98.7%** | 97.4% |
| Rajghat | 0.0% | 93.5% | **98.7%** | 96.1% |
| Govindpur | 0.0% | 84.4% | **88.3%** | 27.3% |

**08:30 IST** achieves >78% coverage at all 1991-2020 usable stations and is the best single fixed observation time for those files. The 2021-2025 Anandpur file shows degraded fixed-time coverage (53% max at 17:30) due to irregular telemetry patterns.

---

## 6. Usability Classification for Regression

| Station | Usable? | Pairs (max) | Key concerns |
|---------|---------|-------------|-------------|
| Anandpur 1991-2020 | ✅ Yes (primary) | 647 | Zero WL must be excluded; 3 flood seasons |
| Anandpur 2021-2025 | ✅ Yes (secondary) | 1,014 | Spike at 944.51 m; 110 days with <6 obs; use with caution |
| Jamsholaghat | ✅ Yes | 399 | 2 flood seasons; long pre-2019 gap |
| Jenapur | ✅ Yes | 647 | 1,202 m coord discrepancy noted; 3 flood seasons |
| Jamshedpur | ✅ Yes | 649 | Zero WL must be excluded; WL near warning level |
| Akhuapada | ✅ Limited | 72 | Single 2014 season only |
| Rajghat | ✅ Limited | 70 | Single 2014 season only |
| Govindpur | ⚠️ UNRESOLVED | 72 | River identity unresolved — use at own risk |
| Adityapur 1991-2020 | ❌ No (REJECTED) | — | Different station; WL range anomalies |
| Adityapur 2021-2025 | ❌ No (REJECTED) | — | Systemic data quality failure |

---

## 7. Summary of Data Quality Issues

| Issue | Files affected | Action required |
|-------|---------------|----------------|
| Zero WL readings (sensor offline code) | Anandpur 1991-2020, Jamshedpur | Exclude from aggregation and pairs |
| Single spike (944.51 m) | Anandpur 2021-2025 | Flag and exclude 1 row (2025-05-17 18:30) — see anomaly report |
| Systemic WL range failure (125–1235 m) | Adityapur 2021-2025 | Exclude entire file from regression |
| Moderate WL anomalies | Adityapur 1991-2020 | Exclude from regression (also REJECTED station) |
| Irregular telemetry / high gap count | Anandpur 2021-2025 (130 day-gaps) | Use daily max only; note gaps in reporting |
| Station identity unresolved | Govindpur | Cannot use for event-labelled tasks |
| Station identity REJECTED | Adityapur (both) | Cannot contribute event-labelled observations |
| Timezone not documented | All files | Treat as IST (UTC+5:30) based on operational context |
| CWC publication latency unknown | All files | Research target only — not operational |
