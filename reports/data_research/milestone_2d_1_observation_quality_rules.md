# Milestone 2D.1 — Observation Quality Control Rules

## 1. Scope and Non-Destructive Principle

These quality-control (QC) rules govern observation filtering for the **6 included CWC stations** (7 CSV files, with Anandpur spanning 2 contiguous files) prior to daily maximum water-level aggregation.

- **Raw source files in `data/raw/cwc/` are never modified or deleted.**
- Exclusions are applied programmatically during daily aggregation and recorded in [`milestone_2d_1_anomaly_exclusion_log.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/data_research/milestone_2d_1_anomaly_exclusion_log.csv).

## 2. File-Level Exclusions (3 Files)

Three CWC files are excluded in full before observation-level QC:

1. **`cwc_wl_govindpur_burhabalang_1991_2020.csv` (Govindpur)** — `FILE_EXCLUDED_IDENTITY`: Unresolved station/basin identity (CWC reports river Burhabalang, whereas INDOFLOODS `gauge-707` is listed under Subernarekha).
2. **`cwc_wl_adityapur_subarnarekha_1991_2020.csv` (Adityapur 1991–2020)** — `FILE_EXCLUDED_IDENTITY`: Rejected station identity (no INDOFLOODS match) and anomalous max reading (624.0 m).
3. **`cwc_wl_adityapur_subarnarekha_2021_2025.csv` (Adityapur 2021–2025)** — `FILE_EXCLUDED_SYSTEMIC`: Systemic telemetry failure (WL 125.29–1,234.58 m; 9,768 consecutive-hour jumps > 5 m) and rejected station identity.

## 3. Observation-Level QC Rules (4 Rules)

Applied to each of the 7 included CWC files individually (using each file's own median and its matched INDOFLOODS warning level):

| Rule ID | Condition | Rationale | Action |
|---|---|---|---|
| `QC_NAN_WL` | `wl` is `NaN` / non-numeric | Missing or unparseable telemetry reading | `EXCLUDE_OBS` |
| `QC_ZERO_OR_NEGATIVE_WL` | `wl <= 0.0` m | Sensor-offline / no-signal code; physically impossible at gauge datums whose valid minima are 32.50–115.03 m (Anandpur, Jamshedpur) | `EXCLUDE_OBS` |
| `QC_DATUM_SHIFT_LOW` | `wl < file_median - 10.0` m | Catches systemwide gauge-datum shift / relative-stage telemetry outage (`2019-09-09` to `2019-09-19`) across all 4 primary stations plus 2 isolated 2014 glitches, without affecting Rajghat (median 6.37 m) | `EXCLUDE_OBS` |
| `QC_GROSS_SPIKE` | `wl > warning_level + 10.0` m | Excludes physically impossible telemetry spikes (e.g., 80.50 m and 944.51 m at Anandpur vs warning 37.44 m and historical peak 40.92 m) while preserving all genuine flood peaks | `EXCLUDE_OBS` |

### Consecutive-Hour Jump Monitoring (Flag Only)

Consecutive observations (≤ 1.5 h apart) with `|ΔWL| > 5.0` m are monitored post-QC without automatic exclusion:
- Anandpur 1991–2020: 2 remaining jumps; Anandpur 2021–2025: 6; Jamsholaghat: 3; Jenapur: 0; Jamshedpur: 1; Akhuapada: 0; Rajghat: 2.

## 4. Summary of Observation-Level Exclusions

| File | Station | Total Rows | `QC_NAN_WL` | `QC_ZERO_OR_NEGATIVE_WL` | `QC_DATUM_SHIFT_LOW` | `QC_GROSS_SPIKE` | Valid Rows | Valid Min (m) | Valid Max (m) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `cwc_wl_anandpur_baitarani_1991_2020.csv` | Anandpur | 13,614 | 0 | 1 | 237 | 0 | 13,376 | 33.30 | 43.75 |
| `cwc_wl_anandpur_baitarani_2021_2025.csv` | Anandpur | 19,940 | 0 | 0 | 0 | 2 | 19,938 | 32.50 | 42.87 |
| `cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv` | Jamsholaghat | 9,433 | 0 | 0 | 238 | 0 | 9,195 | 43.82 | 49.66 |
| `cwc_wl_jenapur_1991_2020.csv` | Jenapur | 14,317 | 0 | 0 | 239 | 0 | 14,078 | 17.64 | 23.29 |
| `cwc_wl_jamshedpur_subarnarekha_1991_2020.csv` | Jamshedpur | 14,695 | 0 | 83 | 153 | 0 | 14,459 | 115.03 | 122.22 |
| `cwc_wl_akhuapada_1991_2020.csv` | Akhuapada | 1,809 | 0 | 0 | 0 | 0 | 1,809 | 15.55 | 20.62 |
| `cwc_wl_rajghat_subarnarekha_1991_2020.csv` | Rajghat | 1,730 | 0 | 0 | 0 | 0 | 1,730 | 0.76 | 10.23 |

Total rows logged in `milestone_2d_1_anomaly_exclusion_log.csv`: **956** (953 observation-level exclusions + 3 file-level exclusions).
