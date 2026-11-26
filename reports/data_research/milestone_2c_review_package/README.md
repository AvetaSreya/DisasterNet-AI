# Milestone 2C Evidence Review Package — README

**Project:** DisasterNet AI — Mahanadi River Basin Flood Forecasting  
**Milestone:** 2C — Expanded Data Acquisition and Forecasting Feasibility  
**Prepared:** 2026-11-17  
**Status:** Evidence package complete. Training decision: **NO-GO** (preserved).  
**Auditor role:** Senior hydrological data engineer and research data auditor  

---

## 1. Package Contents

### Root directory (`milestone_2c_review_package/`)

| File | Type | Size (bytes) | Purpose |
|------|------|-------------|---------|
| `floodevents_indofloods.csv` | Raw data | 469,728 | INDOFLOODS flood event records (4,548 rows, 155 gauges) |
| `metadata_indofloods.csv` | Raw metadata | 40,058 | INDOFLOODS gauge metadata (214 gauges, 18 cols) |
| `all_14_gauges_audit.csv` | Report | 5,035 | Per-gauge audit of the 14 watershed stations (25 cols) |
| `alternative_basin_feasibility.csv` | Report | 3,041 | Feasibility assessment for alternative basins (25 cols) |
| `cwc_all_enumerated_stations.csv` | Metadata | 2,588 | CWC CKAN station enumeration (27 stations, 7 cols) |
| `milestone_2c_recommendation.md` | Report | 14,278 | Milestone 2C final recommendation |
| `training_readiness_assessment.md` | Report | 14,905 | Training readiness evaluation |
| `expanded_station_matching.md` | Report | 11,671 | Detailed station matching methodology and results |
| `download_inventory.csv` | Log | 6,179 | Download log for all acquired files (21 entries, 10 cols) |
| `cwc_real_data_coverage.csv` | Report | 2,386 | CWC observation coverage summary (8 rows, 16 cols) |
| `cwc_observation_summary.csv` | Verification | *generated* | Per-file CWC analysis (10 rows, 16 cols) — see §4 |
| `event_overlap_summary.csv` | Verification | *generated* | Event-to-observation overlap per CWC file (10 rows, 15 cols) — see §4 |
| `integrity_manifest.csv` | Verification | *generated* | SHA-256 hashes for all 20 copied files |
| `README.md` | Documentation | *this file* | Provenance, verification and known issues |

### `cwc_observations/` subdirectory

Ten CWC water-level telemetry CSV files downloaded from the India-WRIS / CWC NWDP CKAN portal:

| File | Rows | Obs window | Station | River | Basin |
|------|------|-----------|---------|-------|-------|
| `cwc_wl_adityapur_subarnarekha_1991_2020.csv` | 10,210 | 2019-06-12→2020-12-31 | Adityapur | Subarnarekha | Subernarekha |
| `cwc_wl_adityapur_subarnarekha_2021_2025.csv` | 31,202 | 2021-01-01→2025-12-30 | Adityapur | Subarnarekha | Subernarekha |
| `cwc_wl_akhuapada_1991_2020.csv` | 1,809 | 2014-06-16→2014-09-26 | Akhuapada | Baitarani | Brahmani and Baitarni |
| `cwc_wl_anandpur_baitarani_1991_2020.csv` | 13,614 | 2014-06-16→2020-12-31 | Anandpur | Baitarani | Brahmani and Baitarni |
| `cwc_wl_anandpur_baitarani_2021_2025.csv` | 19,940 | 2021-01-01→2025-12-29 | Anandpur | Baitarani | Brahmani and Baitarni |
| `cwc_wl_govindpur_burhabalang_1991_2020.csv` | 1,104 | 2014-06-16→2014-09-26 | Govindpur (NH5 Road Bridge) | Burhabalang | Subernarekha |
| `cwc_wl_jamshedpur_subarnarekha_1991_2020.csv` | 14,695 | 2014-06-16→2020-12-31 | Jamshedpur | Subarnarekha | Subernarekha |
| `cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv` | 9,433 | 2014-06-17→2020-03-18 | Jamsholaghat | Subarnarekha | Subernarekha |
| `cwc_wl_jenapur_1991_2020.csv` | 14,317 | 2014-06-16→2020-12-31 | Jenapur | Brahmani | Brahmani and Baitarni |
| `cwc_wl_rajghat_subarnarekha_1991_2020.csv` | 1,730 | 2014-06-16→2014-09-26 | Rajghat | Subarnarekha | Subernarekha |

**CWC file schema (all 10 files, 23 columns):** `SlNo`, `Station`, `Agency`, `State`, `River`, `Basin`, `Latitude`, `Longitude`, `Data Acquisition Time` (format: `%d-%m-%Y %H:%M`), `River Water Level Telemetry Hourly (meter)` (string → float), plus 13 auxiliary columns.

> [!NOTE] All CWC CKAN resources are labelled "1991–2020" or "2021–2025", but actual telemetry starts 2014-06-16 regardless of the resource name label. Pre-2014 data is not available via the CKAN API.

---

## 2. Source File Origins

| Copied File | Original Path |
|-------------|--------------|
| `floodevents_indofloods.csv` | `data/raw/indofloods/floodevents_indofloods.csv` |
| `metadata_indofloods.csv` | `data/raw/indofloods/metadata_indofloods.csv` |
| `all_14_gauges_audit.csv` | `reports/data_research/all_14_gauges_audit.csv` |
| `alternative_basin_feasibility.csv` | `reports/data_research/alternative_basin_feasibility.csv` |
| `cwc_all_enumerated_stations.csv` | `data/raw/cwc/cwc_all_enumerated_stations.csv` |
| `milestone_2c_recommendation.md` | `reports/data_research/milestone_2c_recommendation.md` |
| `training_readiness_assessment.md` | `reports/data_research/training_readiness_assessment.md` |
| `expanded_station_matching.md` | `reports/data_research/expanded_station_matching.md` |
| `download_inventory.csv` | `reports/data_research/download_inventory.csv` |
| `cwc_real_data_coverage.csv` | `reports/data_research/cwc_real_data_coverage.csv` |
| `cwc_observations/cwc_wl_*.csv` (×10) | `data/raw/cwc/cwc_wl_*.csv` |

All paths are relative to the primary workspace root:  
`C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\`

---

## 3. Integrity Verification

**Method:** SHA-256 hash comparison (Python `hashlib.sha256`, 1 MB chunks).  
**Result:** All 20 files verified byte-for-byte identical to originals.  
**Manifest:** `integrity_manifest.csv` — columns: `file, status, orig_bytes, copy_bytes, orig_sha256, copy_sha256`.

No original source files were modified.

---

## 4. Generated Verification Files

### `cwc_observation_summary.csv`
Per-file analysis of each CWC CSV. 16 columns:
`filename, station_name, river, basin, state, file_size_bytes, total_rows, total_columns, first_observation, last_observation, unique_dates, unique_timestamps, duplicate_timestamps, nat_timestamps, missing_water_level_count, sampling_pattern`

**Key findings:**
- All 10 files: 0 duplicate timestamps, 0 NaT timestamps, hourly sampling (median gap 60 min)
- Only exception: `adityapur_2021_2025.csv` has 4 missing water-level values (non-parseable strings)
- All other files: 0 missing water-level values

### `event_overlap_summary.csv`
Event-to-CWC observation overlap, with leakage-safe labelling applied. 15 columns:
`gauge_id, gauge_num, cwc_station, match_basis, basin, river, station_name_cwc, total_events, observation_start, observation_end, events_in_observation_period, valid_positive_examples, defensible_negative_examples, positive_dates, unresolved_issues`

**Labelling rule applied:**
> Day D is a valid positive if: (1) a CWC water-level observation exists on D; (2) an INDOFLOODS event *starts* on D+1; and (3) D is not inside the exclusion zone (event window + 2 recession days).

**Verified results:**

| CWC Station | Gauge | Events in window | Valid Positives | Defensible Negatives | Positive Dates |
|-------------|-------|-----------------|----------------|---------------------|----------------|
| Anandpur (1991-2020) | 739 | 5 | **3** | 659 | 2014-07-20, 2014-08-04, 2014-08-09 |
| Anandpur (2021-2025) | 739 | 0 | 0 | 1,116 | — |
| Jamsholaghat | 727 | 1 | **1** | 414 | 2019-10-25 |
| Govindpur NH5 | 707 | 1 | **1** | 73 | 2014-08-04 |
| Jenapur | 759 | 2 | **1** | 669 | 2014-08-05 |
| Jamshedpur | 308 | 1 | 0 | 674 | No obs on 2017-07-25 |
| Adityapur 1991-2020 | 308 (proxy) | 0 | 0 | 487 | — |
| Adityapur 2021-2025 | 308 (proxy) | 0 | 0 | 1,365 | — |
| Akhuapada | 694 | 0 | 0 | 78 | — |
| Rajghat | 731 | 0 | 0 | 77 | — |

**Total: 6 valid positives, 5,612 defensible negatives** (across all 10 CWC files, unduplicated per file).

---

## 5. INDOFLOODS Verification Statistics

Verified from `floodevents_indofloods.csv` and `metadata_indofloods.csv`:

| Fact | Verified Value |
|------|---------------|
| Total event rows | 4,548 |
| Unique gauge IDs with events | 155 |
| Duplicate EventIDs | 0 |
| NaT Start Dates | 0 |
| NaT End Dates | 0 |
| Total gauges in metadata | 214 |
| Gauges in metadata without events | 59 |
| 14-gauge watershed selection — gauges matched in metadata | 14/14 |
| Mahanadi basin gauges | 1 (Naraj, gauge-734) |
| Mahanadi events | 1 (2018-07-23) |

**14 watershed stations (sorted by event count):**

| Gauge | Station | Basin | Events | Earliest | Latest |
|-------|---------|-------|--------|----------|--------|
| 130 | Jagdalpur | Godavari | 123 | 1966-09-04 | 2020-05-21 |
| 85 | Srikakulam | East flowing rivers (Mahanadi–Pennar) | 83 | 1990-09-04 | 2020-04-24 |
| 739 | Anandapur | Brahmni–Baitarni | 78 | 1972-08-14 | 2017-07-24 |
| 707 | Govindapur (NH5) | Subernarekha | 48 | 1994-07-15 | 2018-10-13 |
| 768 | Kashinagar | East flowing rivers (Mahanadi–Pennar) | 45 | 2014-05-27 | 2019-11-01 |
| 715 | Purushottampur | East flowing rivers (Mahanadi–Pennar) | 34 | 1990-10-09 | 2018-10-12 |
| 724 | Gunupur | East flowing rivers (Mahanadi–Pennar) | 28 | 1991-07-29 | 2018-10-12 |
| 759 | Jenapur | Brahmni–Baitarni | 28 | 1991-08-13 | 2017-07-29 |
| 308 | Jamshedpur | Subarnarekha | 20 | 1973-09-03 | 2017-07-26 |
| 727 | Jamsholaghat | Subarnarekha | 18 | 2004-08-15 | 2019-10-26 |
| 731 | Rajghat | Subarnarekha | 11 | 2017-07-25 | 2018-09-24 |
| 705 | Rengali dam u/s | Brahmani and Baitarni | 1 | 2019-07-28 | 2019-07-28 |
| 694 | Akhuapada | Brahmni–Baitarni | 1 | 2018-07-23 | 2018-07-23 |
| 734 | Naraj | Mahanadi | 1 | 2018-07-23 | 2018-07-23 |

---

## 6. Known Inconsistencies

> [!WARNING]
> The following inconsistencies exist in the source reports. They are documented here and must NOT be corrected by silently modifying the source files.

### A. gauge-308 `cwc_obs_days` in `alternative_basin_feasibility.csv`
The feasibility CSV reports `cwc_obs_days = 1365` for gauge-308 (Jamshedpur). This reflects the last-written batch result, which used Adityapur 2021–2025 (1,365 observation days). The correct primary CWC match is Jamshedpur 1991–2020 (674 unique observation days). The figure in the CSV is misleading.  
**Impact:** Does not change the training decision (0 valid positives for gauge-308 regardless of which file is used).

### B. `anandpur_baitarani_2021_2025.csv` row count discrepancy
The download script reported 9,940 rows for this file. Actual file inspection shows **19,940 rows** (3,375,083 bytes). The script output was truncated. The file on disk is correct.

### C. Leakage audit not re-run after Milestone 2C
`leakage_audit_features.json` (12 tests: 11 PASS, 1 INFO) was produced during Milestone 2B. It has not been re-run against the full 10-file CWC dataset assembled in 2C. The 14 previously-tested features remain unchanged; no new features were added.

### D. IMD rainfall features not joined
The preliminary dataset (`data/processed/flood_forecasting_dataset_preliminary.parquet`) contains `imd_rain_*` columns that are all `None`. IMD data is available for 2020 only (`D:\DisasterNet-AI\data\raw\imd\rain\2020.grd`) and was not joined. The dataset cannot support rainfall-driven features in its current state.

---

## 7. Remaining Uncertainties

1. **Pre-2014 CWC water-level data** — not available via CKAN API regardless of resource name label. India-WRIS web portal requires manual authentication and browser-based download. Anandpur (gauge-739) has 73 of 78 events before 2014; obtaining pre-2014 data could increase valid positives from 3 → ~36–40.

2. **Six Mahanadi main-stem stations** (Basantpur, Tikerpara, Kantamal, Hirakud, Kesinga, Salebhata) — remain inaccessible via CKAN; require India-WRIS manual download or alternative official sources.

3. **IMD rainfall spatial join** — not performed for any station outside 2020. Daily 0.25° gridded rainfall must be spatially extracted per station and merged.

4. **Adityapur as gauge-308 proxy** — 4.8 km separation, same river (Subarnarekha), same state (Jharkhand). Used as proxy only; Jamshedpur is the primary match. Adityapur observations start 2019-06-12; all Jamshedpur events end 2017-07-26, so no positive examples are possible.

5. **Govindpur NH5 river identity** — Govindpur CWC file reports Burhabalang river; INDOFLOODS gauge-707 is "Govindapur (nh5 road bridge)" with Subernarekha basin. River name differs but coordinates are exact. Noted discrepancy; basin membership is consistent.

---

## 8. How Files Support the 2C Investigation

| File | Supports |
|------|---------|
| `floodevents_indofloods.csv` | Ground truth flood event dates and gauge IDs |
| `metadata_indofloods.csv` | Station coordinates, basin assignment, record dates |
| `all_14_gauges_audit.csv` | Per-gauge basin membership, CWC match availability |
| `alternative_basin_feasibility.csv` | Label count estimates if basin scope expands |
| `cwc_all_enumerated_stations.csv` | All available CKAN stations with coordinates |
| `expanded_station_matching.md` | Matching methodology and evidence per station pair |
| `cwc_observations/*.csv` | Actual water-level observations used for labelling |
| `cwc_observation_summary.csv` | Confirms data quality, timestamp integrity, missingness |
| `event_overlap_summary.csv` | Traceable label counts under the leakage-safe rule |
| `download_inventory.csv` | Download provenance (URLs, dates, checksums) |
| `cwc_real_data_coverage.csv` | Concise observation coverage per station |
| `training_readiness_assessment.md` | Full NO-GO justification |
| `milestone_2c_recommendation.md` | Recommended next steps (India-WRIS, regression alternative) |

---

## 9. Final Validation Confirmation

- [x] All 20 copied files verified byte-for-byte against originals (SHA-256)
- [x] Original source files not modified
- [x] All report and CSV outputs openable and parseable
- [x] No model training performed
- [x] No synthetic data created
- [x] No forecasting target changed
- [x] No scope change (Mahanadi→alternative basin not approved)
- [x] **NO-GO training decision preserved**
- [x] All quantitative claims traceable to actual downloaded files
- [x] No proximity-only station matching accepted
- [x] Pre-2014 CWC data gap documented; not filled with invented observations

---

*Package prepared by: DisasterNet AI — Milestone 2C Evidence Auditor*  
*Do not proceed with model training until a separate explicit training approval is issued.*
