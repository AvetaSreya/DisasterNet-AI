# Milestone 2G — Integrity Audit

| Check | Status | Details |
|---|---|---|
| `1_imd_8_files_unchanged` | **PASS** | checked=8 files against 2F manifest |
| `2_milestone_2d1_daily_unchanged` | **PASS** | sha256=d45f0e34b429c265 |
| `3_milestone_2d1_pairs_unchanged` | **PASS** | sha256=9a193e0f0f4bee2e |
| `4_row_count_2991_preserved` | **PASS** | rows=2991 |
| `5_target_unchanged` | **PASS** | exact match |
| `6_no_D_or_D1_rainfall_features` | **PASS** | forbidden_cols=[] |
| `7_no_negative_or_missing_rain_features` | **PASS** | neg=0, nan=0 |
| `8_sum_3d_arithmetic_consistent` | **PASS** | max_diff=0.00000 |

## Non-Modification & Compliance Confirmation
- Raw CWC CSVs (`data/raw/cwc/*.csv`) and raw INDOFLOODS files (`data/raw/indofloods/*`): **Unchanged**.
- Milestone 2D.1 & 2F reports and checksum manifest: **Unchanged**.
- No zero-filling of missing rainfall, no interpolation/synthetic data, no model training or evaluation performed.

**Overall Integrity Status:** **PASS**
