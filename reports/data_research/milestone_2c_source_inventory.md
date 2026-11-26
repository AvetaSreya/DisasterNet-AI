# Milestone 2C — Source File Inventory and Evidence Verification
**DisasterNet AI · Compiled 2026-11-17 · Research Data Audit**

> [!IMPORTANT]
> **Context note:** This inventory request arrived at 08:47 IST on 2026-11-17, after the Milestone 2C
> investigation had already been completed in the same session (downloads: 08:21–08:34 IST; analysis:
> 08:22–08:29 IST). All file contents reported here are **verified from actual inspection of live files**,
> not estimated from filenames. The workspace therefore reflects the **post-2C state**, not the pre-2C state.
> The inventory is accurate and complete for the actual current workspace.

---

## 1. Workspace Inspection Summary

### Primary Workspace: `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\`

| Directory | Contents |
|-----------|----------|
| `data/raw/indofloods/` | 6 files: event CSV, metadata CSV, catchment CSV, shapefiles ZIP, precipitation CSV, Zenodo API JSON |
| `data/raw/cwc/` | 12 files: 10 hourly water-level CSVs (verified readable), 2 enumeration CSVs |
| `data/raw/imd/` | **Empty** — IMD files stored on D:\ drive only |
| `data/interim/` | `station_registry.csv` (19 rows) |
| `data/processed/` | `flood_forecasting_dataset_preliminary.parquet` (751 rows, 18 cols) |
| `reports/data_research/` | 19 report files (CSV, JSON, MD) |
| `src/` | 7 Python pipeline scripts |
| `tests/` | `test_leakage.py` |

### Secondary Workspace: `D:\DisasterNet-AI\`

| Directory | Contents |
|-----------|----------|
| `data/raw/imd/rain/` | `2020.grd` — 24.3 MB, IMD 0.25° daily rainfall, year 2020 only |
| `data/raw/indofloods/` | Identical copies of all 5 INDOFLOODS files |
| `data/interim/` | `mahanadi_watershed_stations.csv` (14 rows), `mahanadi_watershed_events.csv` (519 rows) |
| `logs/` | `cwc_ckan_probe_20261103_081748.json` (Phase 1 CKAN probe), `indofloods_download.json` |
| `reports/data_research/` | 10 Phase-1 research reports (older, pre-2B) |

---

## 2. Relevant Files and Exact Paths

### INDOFLOODS Raw Data

| # | Filename | Full Path | Size | Format | Verified |
|---|----------|-----------|------|--------|----------|
| 1 | `floodevents_indofloods.csv` | `C:\...\DisasterNet\data\raw\indofloods\floodevents_indofloods.csv` | 469,728 B | CSV | ✅ |
| 2 | `metadata_indofloods.csv` | `C:\...\DisasterNet\data\raw\indofloods\metadata_indofloods.csv` | 40,058 B | CSV | ✅ |
| 3 | `catchment_characteristics_indofloods.csv` | `C:\...\DisasterNet\data\raw\indofloods\catchment_characteristics_indofloods.csv` | 146,653 B | CSV | ✅ |
| 4 | `catchments_shapefiles_indofloods.zip` | `C:\...\DisasterNet\data\raw\indofloods\catchments_shapefiles_indofloods.zip` | 664,787 B | ZIP/SHP | ✅ |
| 5 | `precipitation_variables_indofloods.csv` | `C:\...\DisasterNet\data\raw\indofloods\precipitation_variables_indofloods.csv` | 677,548 B | CSV | ✅ |
| 6 | `zenodo_api.json` | `C:\...\DisasterNet\data\raw\indofloods\zenodo_api.json` | 16,537 B | JSON (UTF-8 BOM) | ✅ |

### CWC Water-Level Downloads

| # | Filename | Full Path | Rows | Station | Date Range | Verified |
|---|----------|-----------|------|---------|------------|----------|
| 7 | `cwc_wl_akhuapada_1991_2020.csv` | `C:\...\cwc\cwc_wl_akhuapada_1991_2020.csv` | 1,809 | Akhuapada | 2014-06-16→2014-09-26 | ✅ |
| 8 | `cwc_wl_jenapur_1991_2020.csv` | `C:\...\cwc\cwc_wl_jenapur_1991_2020.csv` | 14,317 | Jenapur | 2014-06-16→2020-12-31 | ✅ |
| 9 | `cwc_wl_adityapur_subarnarekha_1991_2020.csv` | `C:\...\cwc\...` | 10,210 | Adityapur | 2019-06-12→2020-12-31 | ✅ |
| 10 | `cwc_wl_adityapur_subarnarekha_2021_2025.csv` | `C:\...\cwc\...` | 31,202 | Adityapur | 2021-01-01→2025-12-30 | ✅ |
| 11 | `cwc_wl_jamshedpur_subarnarekha_1991_2020.csv` | `C:\...\cwc\...` | 14,695 | Jamshedpur | 2014-06-16→2020-12-31 | ✅ |
| 12 | `cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv` | `C:\...\cwc\...` | 9,433 | Jamsholaghat | 2014-06-17→2020-03-18 | ✅ |
| 13 | `cwc_wl_govindpur_burhabalang_1991_2020.csv` | `C:\...\cwc\...` | 1,104 | Govindpur NH5 | 2014-06-16→2014-09-26 | ✅ |
| 14 | `cwc_wl_rajghat_subarnarekha_1991_2020.csv` | `C:\...\cwc\...` | 1,730 | Rajghat | 2014-06-16→2014-09-26 | ✅ |
| 15 | `cwc_wl_anandpur_baitarani_1991_2020.csv` | `C:\...\cwc\...` | 13,614 | Anandpur | 2014-06-16→2020-12-31 | ✅ |
| 16 | `cwc_wl_anandpur_baitarani_2021_2025.csv` | `C:\...\cwc\...` | 19,940 | Anandpur | 2021-01-01→2025-12-29 | ✅ |

### CWC Enumeration Files

| # | Filename | Full Path | Rows | Contents | Verified |
|---|----------|-----------|------|----------|----------|
| 17 | `cwc_all_enumerated_stations.csv` | `C:\...\cwc\cwc_all_enumerated_stations.csv` | 27 | Full CKAN station list across 4 resources | ✅ |
| 18 | `cwc_stations_enumerated.csv` | `C:\...\cwc\cwc_stations_enumerated.csv` | 3 | Phase-1 partial enumeration (outdated) | ✅ |

### IMD Rainfall

| # | Filename | Full Path | Size | Verified |
|---|----------|-----------|------|----------|
| 19 | `2020.grd` | `D:\DisasterNet-AI\data\raw\imd\rain\2020.grd` | 25,495,560 B | ✅ |

### Processed / Interim Data

| # | Filename | Full Path | Rows/Size | Verified |
|---|----------|-----------|-----------|----------|
| 20 | `flood_forecasting_dataset_preliminary.parquet` | `C:\...\data\processed\...` | 751 rows, 18 cols | ✅ |
| 21 | `station_registry.csv` | `C:\...\data\interim\station_registry.csv` | 19 rows, 24 cols | ✅ |

### Phase-1 Interim Files (D:\ drive)

| # | Filename | Full Path | Rows | Verified |
|---|----------|-----------|------|----------|
| 22 | `mahanadi_watershed_stations.csv` | `D:\DisasterNet-AI\data\interim\...` | 14 rows | ✅ |
| 23 | `mahanadi_watershed_events.csv` | `D:\DisasterNet-AI\data\interim\...` | 519 rows | ✅ |

### Key Reports

| # | Filename | Full Path | Size | Verified |
|---|----------|-----------|------|----------|
| 24 | `all_14_gauges_audit.csv` | `C:\...\reports\data_research\...` | 14 rows, 25 cols | ✅ |
| 25 | `alternative_basin_feasibility.csv` | `C:\...\reports\data_research\...` | 14 rows, 25 cols | ✅ |
| 26 | `download_inventory.csv` | `C:\...\reports\data_research\...` | 21 rows | ✅ |
| 27 | `cwc_real_data_coverage.csv` | `C:\...\reports\data_research\...` | 8 rows | ✅ |
| 28 | `leakage_audit_features.json` | `C:\...\reports\data_research\...` | 12 tests | ✅ |
| 29 | `milestone_2c_recommendation.md` | `C:\...\reports\data_research\...` | 14,278 B | ✅ |
| 30 | `training_readiness_assessment.md` | `C:\...\reports\data_research\...` | 14,905 B | ✅ |
| 31 | `expanded_station_matching.md` | `C:\...\reports\data_research\...` | 11,671 B | ✅ |
| 32 | `mahanadi_mainstem_access_report.md` | `C:\...\reports\data_research\...` | 6,973 B | ✅ |

---

## 3. File-Content Verification

### `floodevents_indofloods.csv` — VERIFIED READABLE

- **Rows:** 4,548 | **Columns:** 13
- **Columns:** `EventID`, `Start Date`, `End Date`, `Peak Flood Level (m)`, `Peak FL Date`, `Num Peak FL`, `Peak Discharge Q (cumec)`, `Peak Discharge Date`, `Flood Volume (cumec)`, `Event Duration (days)`, `Time to Peak (days)`, `Recession Time (day)`, `Flood Type`
- **Date range:** 1965-07-21 → 2020-09-24
- **Unique gauges:** 155 (some gauges have events, some do not appear in event file)
- **Basin column:** NOT present in this file — basin info comes from `metadata_indofloods.csv`
- **Gauge ID format:** `INDOFLOODS-gauge-{N}-{event_number}` (e.g., `INDOFLOODS-gauge-130-1`)
- **Data type:** Raw event records. Complete for all 155 gauges with events.

### `metadata_indofloods.csv` — VERIFIED READABLE

- **Rows:** 214 | **Columns:** 18
- **Columns:** `GaugeID`, `Warning Level`, `Danger Level`, `Station`, `Latitude`, `Longitude`, `River Name/Tributary/SubTributory`, `Basin`, `State`, `Start_date`, `End_date`, `Level_Entries`, `Streamflow_Entries`, `Privacy`, `Source Catchment Area`, `Catchment Area`, `Area variation (%)`, `Reliability`
- **Coverage:** All 214 INDOFLOODS gauges (including 59 with no events)
- **Contains:** Coordinates, basin membership, record dates, observation counts
- **Data type:** Station metadata. **Complete for all 14 watershed stations.**

### `catchment_characteristics_indofloods.csv` — VERIFIED READABLE

- **Rows:** 155 | **Columns:** 108
- **Contains:** Morphometric, climatic, socioeconomic, land-cover characteristics per catchment
- **Key columns:** `GaugeID`, `Drainage Area`, `Annual Precipitation`, `KoppenGeiger Climate Type`, etc.
- **Note:** 155 gauges (not all 214 — only those with INDOFLOODS event data have catchment characteristics)

### `catchments_shapefiles_indofloods.zip` — VERIFIED READABLE

- **Archive contents:** 776 files = 155 gauges × 5 shapefile components (.cpg, .dbf, .prj, .shp, .shx)
- **Format:** ESRI Shapefile, geographic CRS (WGS84 assumed)
- **Use:** Spatial catchment boundaries for each of the 155 gauges with events

### `precipitation_variables_indofloods.csv` — VERIFIED READABLE, **EXCLUDED**

- **Rows:** 4,548 | **Columns:** 11
- **Columns:** `EventID`, `T1d`, `T2d`, ..., `T10d`
- **Contents:** Post-event integrated precipitation (mm) for days 1–10 relative to event start
- **Status:** **PERMANENTLY EXCLUDED from ML features** — these are computed after the event and introduce temporal leakage. Verified in leakage_audit_features.json.

### `zenodo_api.json` — VERIFIED READABLE (UTF-8 BOM)

- **Size:** 16,537 bytes | **Encoding:** UTF-8 with BOM (must open with `encoding='utf-8-sig'`)
- **Contents:** Zenodo record metadata for DOI 10.5281/zenodo.14584655
- **Keys:** `created`, `modified`, `id`, `doi`, `metadata`, `files`, etc.
- **Use:** Provenance record only — not needed for data analysis

### CWC Water-Level Files — ALL 10 VERIFIED READABLE

**Uniform schema across all 10 files:**

| Column | Type | Notes |
|--------|------|-------|
| `SlNo` | int | Row number |
| `Station` | str | CWC station name |
| `Agency` | str | Always "CWC" |
| `State LGD Code` | int | State numeric code |
| `State` | str | State name |
| `District LGD Code` | int | District code |
| `District` | str | District name |
| `River` | str | River name |
| `Basin` | str | CWC basin name |
| `Latitude`, `Longitude` | float | Station coordinates |
| `Data Acquisition Time` | str→datetime | Format: `%d-%m-%Y %H:%M` |
| `River Water Level Telemetry Hourly (meter)` | str→float | Water level in metres |
| + 12 more metadata columns | | Administrative/geographic metadata |

**All files:** Parseable, complete, no corruption detected.

**Critical finding confirmed:** All files start on or after **2014-06-16** regardless of their "1991–2020" or "2021–2025" resource label.

### `flood_forecasting_dataset_preliminary.parquet` — VERIFIED READABLE

- **Rows:** 751 | **Columns:** 18
- **Stations:** `INDOFLOODS-gauge-694` (Akhuapada), `INDOFLOODS-gauge-759` (Jenapur)
- **Date range:** 2014-06-16 → 2020-12-31
- **Key columns:** `station_id`, `obs_date`, `cwc_wl_max_m`, `cwc_wl_mean_m`, `cwc_hourly_obs_count`, `cwc_missing_pct`, `imd_rain_d1_mm` (None — IMD not yet joined), `flood_next_day`, `is_valid_positive`, `is_valid_negative`, `label_exclusion_reason`, `feature_cutoff_time_ist`, `earliest_label_reference_date`
- **Labels:** 1 valid positive, 747 valid negatives, 3 excluded
- **Status:** Milestone 2B dataset. **Needs rebuild** to include 8 new CWC stations.

### `station_registry.csv` — VERIFIED READABLE

- **Rows:** 19 | **Columns:** 24
- **Coverage:** 10 excluded stations (non-Mahanadi from early scope), 2 Mahanadi-adjacent CWC-confirmed (Akhuapada, Jenapur), 7 Mahanadi main-stem pending
- **Status:** Reflects Milestone 2B scope (Mahanadi-only). **Outdated** — does not include 8 new stations downloaded in 2C.

### `leakage_audit_features.json` — VERIFIED READABLE

- **Audit date:** 2026-11-09 (Milestone 2B)
- **Tests:** 12 total — **11 PASS, 0 FAIL, 1 INFO**
- **Coverage:** Timestamp ordering, feature cutoff time, label construction, duplicate keys, missing data handling, exclusion zones
- **Status:** Valid for 2B dataset. Must be re-run after rebuilding parquet with 2C stations.

---

## 4. Evidence Available for the 14-Gauge Audit

### Available directly from existing files

| Field | Source | Available for all 14? |
|-------|--------|-----------------------|
| Exact gauge ID | `metadata_indofloods.csv` col `GaugeID` | ✅ All 14 |
| Station name | `metadata_indofloods.csv` col `Station` | ✅ All 14 |
| Latitude | `metadata_indofloods.csv` col `Latitude` | ✅ All 14 |
| Longitude | `metadata_indofloods.csv` col `Longitude` | ✅ All 14 |
| River name | `metadata_indofloods.csv` col `River Name/Tributary/SubTributory` | ✅ All 14 |
| Basin | `metadata_indofloods.csv` col `Basin` | ✅ All 14 |
| Record start/end | `metadata_indofloods.csv` cols `Start_date`, `End_date` | ✅ All 14 |
| Level entries count | `metadata_indofloods.csv` col `Level_Entries` | ✅ All 14 |
| Privacy (Open/Restricted) | `metadata_indofloods.csv` col `Privacy` | ✅ All 14 |
| Flood event count | `floodevents_indofloods.csv` grouped by gauge | ✅ All 14 |
| Event date range | `floodevents_indofloods.csv` `Start Date` min/max per gauge | ✅ All 14 |
| Flood type breakdown | `floodevents_indofloods.csv` col `Flood Type` | ✅ All 14 |
| Catchment area | `catchment_characteristics_indofloods.csv` | ✅ 14/14 (all have catchment data) |
| Catchment shapefile | `catchments_shapefiles_indofloods.zip` | ✅ All 14 |
| CWC CKAN station match | `cwc_all_enumerated_stations.csv` (27 stations, 4 resources) | ✅ 7/14 confirmed; 7/14 not in CKAN |
| CWC actual observations | Downloaded CSV files | ✅ 7 stations downloaded; 7 not in CKAN |
| Warning/Danger levels | `metadata_indofloods.csv` cols `Warning Level`, `Danger Level` | ✅ All 14 |

### Missing or requiring external verification

| Field | Status | Why missing |
|-------|--------|-------------|
| Official CWC station ID | ❌ Not in any file | CWC uses numeric IDs not in INDOFLOODS; would require India-WRIS lookup |
| Pre-2014 CWC water-level observations | ❌ Not downloaded | CKAN telemetry starts 2014-06-16; India-WRIS manual download required |
| Jagdalpur (gauge-130) CWC data | ❌ Not in CKAN | Godavari/Chhattisgarh not in NWDP CKAN |
| Srikakulam (gauge-85) CWC data | ❌ Not in CKAN | East-flowing AP not in NWDP CKAN |
| Kashinagar (gauge-768) CWC data | ❌ Not in CKAN | East-flowing Odisha not in NWDP CKAN |
| Purushottampur (gauge-715) CWC data | ❌ Not in CKAN | East-flowing Odisha not in NWDP CKAN |
| Gunupur (gauge-724) CWC data | ❌ Not in CKAN | East-flowing Odisha not in NWDP CKAN |
| Rengali dam u/s (gauge-705) CWC data | ❌ Not enumerated | Station not found in Brahmani 1991-2020 or 2021-2025 CKAN |
| Naraj (gauge-734) CWC data | ❌ Blocked | Mahanadi: no CKAN resource; India-WRIS only |
| Catchment-to-station mapping | ⚠️ Partial | INDOFLOODS shapefiles cover the 14, but no official CWC catchment GIS available |

---

## 5. Evidence Available for Mahanadi Main-Stem Stations

### Stations: Basantpur, Tikerpara, Kantamal, Hirakud, Kesinga, Salebhata

| Evidence Type | Available | Source |
|---------------|-----------|--------|
| Station names | ✅ | `station_registry.csv` rows 12–18 |
| Approximate coordinates | ✅ Approximate | `station_registry.csv` (not from official CWC metadata) |
| Official CWC station IDs | ❌ | Not in any downloaded file |
| INDOFLOODS flood events | ❌ 0 events | Mahanadi basin: 1 gauge (Naraj), 1 event only |
| CWC water-level observations | ❌ | Not downloaded; `cwc_real_data_coverage.csv` records ACCESS_BLOCKED |
| Previous download attempt | ✅ Documented | `cwc_real_data_coverage.csv` rows 2–7: "India-WRIS (JavaScript SPA — not programmatically accessible)" |
| Resource IDs or API endpoints | ⚠️ Partial | `D:\DisasterNet-AI\logs\cwc_ckan_probe_20261103_081748.json` has CKAN package list but no Mahanadi WL resource |
| Error messages | ✅ | `download_failures.log`, `cwc_real_data_coverage.csv` download_status column |
| Manually downloaded observations | ❌ | None exist |
| India-WRIS manual instructions | ✅ Documented | `mahanadi_mainstem_access_report.md` |

**Verified conclusion:** Even if all 6 Mahanadi CWC stations were downloaded from India-WRIS, there is only **1 INDOFLOODS flood event** on the Mahanadi main stem (Naraj, gauge-734, 2018-07-23). The positive label class cannot exceed 1 from INDOFLOODS alone.

---

## 6. Evidence Available for Alternative Basin Comparison

### Brahmani–Baitarani

| Evidence | Available | Source |
|----------|-----------|--------|
| INDOFLOODS events | ✅ 107 events (Anandapur 78, Jenapur 28, Akhuapada 1) | `floodevents_indofloods.csv` |
| Station metadata | ✅ All 3 stations | `metadata_indofloods.csv` |
| CWC observations | ✅ Anandpur: 13,614 rows (2014–2020) + 19,940 rows (2021–2025); Jenapur: 14,317 rows; Akhuapada: 1,809 rows | 4 CSV files |
| Valid positives | ✅ **4** (Anandpur: 3, Jenapur: 1) | Computed from labelling script |
| Event-to-station match | ✅ Confirmed by exact coordinates | `cwc_all_enumerated_stations.csv` + `metadata_indofloods.csv` |
| Pre-2014 events missing | ⚠️ 73/78 Anandpur events are pre-2014 — no CWC data | CKAN telemetry gap |

### Subarnarekha / Subernarekha

| Evidence | Available | Source |
|----------|-----------|--------|
| INDOFLOODS events | ✅ 97 events (Govindpur 48, Jamshedpur 20, Jamsholaghat 18, Rajghat 11, Jamsholaghat overlap) | `floodevents_indofloods.csv` |
| Station metadata | ✅ All 4 stations | `metadata_indofloods.csv` |
| CWC observations | ✅ Jamshedpur: 14,695 rows; Jamsholaghat: 9,433 rows; Govindpur: 1,104 rows; Rajghat: 1,730 rows; Adityapur: 10,210 (1991–2020) + 31,202 (2021–2025) | 6 CSV files |
| Valid positives | ✅ **2** (Jamsholaghat: 1, Govindpur: 1) | Computed |
| Pre-2014 events | ⚠️ 47/48 Govindpur events, 19/20 Jamshedpur events are pre-2014 | CKAN gap |

### Godavari (Jagdalpur, gauge-130)

| Evidence | Available | Source |
|----------|-----------|--------|
| INDOFLOODS events | ✅ 123 events, 1965–2020 | `floodevents_indofloods.csv` |
| Station metadata | ✅ | `metadata_indofloods.csv` |
| CWC observations | ❌ Not in CKAN | No Godavari/Chhattisgarh resource |
| Valid positives | ❌ 0 | Cannot compute without observations |

### East-Flowing Rivers (Srikakulam, Kashinagar, Purushottampur, Gunupur)

| Evidence | Available | Source |
|----------|-----------|--------|
| INDOFLOODS events | ✅ 190 total | `floodevents_indofloods.csv` |
| Station metadata | ✅ | `metadata_indofloods.csv` |
| CWC observations | ❌ Not in CKAN | No dedicated CKAN WL resource |
| Valid positives | ❌ 0 | Cannot compute without observations |

---

## 7. Missing Files and Missing Fields

### Missing Files

| File | Needed For | How to Obtain |
|------|-----------|---------------|
| CWC pre-2014 water-level for Anandapur | 73 of 78 flood events | India-WRIS manual download (State: Odisha, River: Baitarani, Station: Anandapur) |
| CWC pre-2014 water-level for Jamshedpur | 19 of 20 flood events | India-WRIS manual download (State: Jharkhand, River: Subarnarekha, Station: Jamshedpur) |
| CWC pre-2014 water-level for Govindpur | 47 of 48 flood events | India-WRIS manual download (State: Odisha, River: Burhabalang, Station: Govindpur) |
| IMD rainfall 2014–2019 | Features for existing obs-days | `imdlib.get_data('rain', 2014, 2019)` → `D:\DisasterNet-AI\data\raw\imd\rain\` |
| CWC WL for Jagdalpur / East-flowing stations | Alternative basin comparison | No CKAN resource; India-WRIS manual download required |
| Official CWC station ID registry | Station ID matching | Not publicly available in machine-readable form |
| Any Mahanadi main-stem CWC WL data | Mahanadi path | India-WRIS manual download (blocked programmatically) |

### Missing Fields in Existing Files

| File | Missing Field | Impact |
|------|--------------|--------|
| `flood_forecasting_dataset_preliminary.parquet` | `imd_rain_d1_mm` etc. are `None` | IMD not joined yet — 7 rainfall features missing |
| `station_registry.csv` | 8 new CWC stations (Jamshedpur, Jamsholaghat, Govindpur, Rajghat, Anandpur×2, Adityapur 2021-2025) | Registry is from 2B; needs update |
| `alternative_basin_feasibility.csv` | gauge-308 `cwc_obs_days` double-counts Adityapur+Jamshedpur | Adityapur = proxy station, Jamshedpur = direct match; not same obs days |
| `cwc_real_data_coverage.csv` | Shows only 2 downloaded stations (2B) | Does not reflect 8 new 2C downloads |

---

## 8. Files to Upload to ChatGPT

### Required uploads (cannot be re-created from other files)

| Priority | Filename | Why needed | Information it contains |
|----------|----------|-----------|------------------------|
| **P1** | `floodevents_indofloods.csv` | Primary event source for all label construction | 4,548 events, 155 gauges, start/end dates, flood type, peak levels |
| **P1** | `metadata_indofloods.csv` | Station coordinates, basin, river, record dates for all 214 gauges | Required for gauge-to-station matching and basin identification |
| **P1** | `all_14_gauges_audit.csv` | Complete verified 14-station audit with CWC status | 25 columns including confirmed CKAN matches, event counts, download status |
| **P1** | `alternative_basin_feasibility.csv` | Quantitative readiness for all 14 stations | CWC obs days, valid positives, negatives, geo/temporal match confidence |
| **P2** | `cwc_all_enumerated_stations.csv` | Full CKAN station inventory | 27 stations across 4 resources with coordinates |
| **P2** | `milestone_2c_recommendation.md` | Full 2C investigation report and recommendation | All findings, analysis, paths forward |
| **P2** | `training_readiness_assessment.md` | 2B + 2C combined readiness decision | 11-test leakage audit summary + 2C addendum with NO-GO decision |
| **P3** | `download_inventory.csv` | Provenance for all 21 downloaded files | Basenames, sources, sizes, verification status |
| **P3** | `expanded_station_matching.md` | Detailed CKAN match analysis with Section 3 confirmation | Confirmed matches, download results, root cause |

### Optional / contextual (useful but not strictly required)

| Priority | Filename | Why |
|----------|----------|-----|
| **P4** | `cwc_real_data_coverage.csv` | Documents 6 blocked Mahanadi stations — context for scope discussion |
| **P4** | `mahanadi_mainstem_access_report.md` | Contains India-WRIS manual download steps — only needed if proceeding with Path A |
| **P4** | `station_registry.csv` | 2B station registry — superseded by all_14_gauges_audit.csv for 2C purposes |

### Unnecessary uploads (information already in other files)

| Filename | Why unnecessary |
|----------|----------------|
| `precipitation_variables_indofloods.csv` | Permanently excluded (temporal leakage). No use in any downstream step. |
| `catchment_characteristics_indofloods.csv` | 108 morphometric/climatic columns — not needed unless doing catchment-based feature engineering (not on roadmap) |
| `catchments_shapefiles_indofloods.zip` | GIS file — not usable in ChatGPT; only needed if plotting maps |
| `zenodo_api.json` | Provenance metadata only — no analysis value |
| `cwc_stations_enumerated.csv` (old) | Superseded by `cwc_all_enumerated_stations.csv` |
| Individual CWC WL CSVs | 10 files × ~2–6 MB = too large for ChatGPT upload. Summary statistics are in `alternative_basin_feasibility.csv`. Upload only if reviewing specific rows. |
| `2020.grd` | Binary file — not readable in ChatGPT |
| `flood_forecasting_dataset_preliminary.parquet` | 2B-only dataset, superseded by 2C analysis. Summary in reports. |

---

## 9. Recommended Next Steps

### Immediate (no downloads needed)

1. **Review this inventory** and confirm the scope decision (Path A, B, or C) from `milestone_2c_recommendation.md`
2. **Upload the P1 files** to continue analysis in ChatGPT if needed

### If Path A approved (Brahmani–Baitarani via India-WRIS)

3. Manual India-WRIS download: Anandapur (Baitarani, Odisha) — instructions in `mahanadi_mainstem_access_report.md`
4. Manual India-WRIS download: Jamshedpur (Subarnarekha, Jharkhand)
5. Download IMD 2014–2020 rainfall (automated, ~70 MB)
6. Rebuild `flood_forecasting_dataset_preliminary.parquet` with all stations
7. Re-run 12 leakage tests

### If Path B approved (Water-Level Regression)

3. Download IMD 2014–2025 rainfall
4. Build regression dataset from Anandpur + Adityapur + Jenapur (4,314 combined obs-days)
5. No INDOFLOODS events needed

### If Path C (Mahanadi-only)

3. Manual India-WRIS for all 6 Mahanadi stations
4. Source an independent flood event database (CWC flood bulletins, Odisha SDMA) — INDOFLOODS has only 1 Mahanadi event
