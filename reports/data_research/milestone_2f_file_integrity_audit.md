# Milestone 2F — File Integrity & Non-Modification Audit

## 1. IMD Grid Integrity Verification (All 8 Years)

Every acquired `.grd` file (`2014`, `2019`, `2021`, `2022`, `2023`, `2024`, `2025`) and the existing `2020.grd` passed all structural and scientific checks:
- **Exact Grid Match:** `(n_days, 129, 135)` with `lat = [6.5, 38.5]` and `lon = [66.5, 100.0]` at `0.25°` step (`lat_lon_match_2020 = True` for all 8 files).
- **Leap-Year Day Counts:** `366` days for `2020` and `2024` (`25,495,560` bytes each); `365` days for `2014, 2019, 2021, 2022, 2023, 2025` (`25,425,900` bytes each).
- **Date & Value Integrity:** `0` duplicate dates, `0` missing dates, `0` negative valid values, `0` infinite values.

## 2. Baseline Non-Modification Checksum Verification

| File | Pre-2F SHA-256 | Post-2F SHA-256 | Status |
|---|---|---|---|
| `D:\DisasterNet-AI\data\raw\imd\rain\2020.grd` | `e19532760221e68711132c98f05cc3ceb7b399e55dbe9bd35b02589bbf2e46ff` | `e19532760221e68711132c98f05cc3ceb7b399e55dbe9bd35b02589bbf2e46ff` | **UNCHANGED** |
| `data/processed/milestone_2d_1_daily_max_water_level.csv` | `d45f0e34b429c2650a62f81374c14ac84f90d02007fa2e2a9e730f7392da4bd6` | `d45f0e34b429c2650a62f81374c14ac84f90d02007fa2e2a9e730f7392da4bd6` | **UNCHANGED** |
| `data/processed/milestone_2d_1_regression_pairs.csv` | `9a193e0f0f4bee2eee78c2d9a3bcb3cf61c73e852b698b06cdd2856ca17bb072` | `9a193e0f0f4bee2eee78c2d9a3bcb3cf61c73e852b698b06cdd2856ca17bb072` | **UNCHANGED** |

## 3. Compliance Confirmation

- Raw CWC files (`data/raw/cwc/*.csv`): **Unchanged**.
- Raw INDOFLOODS files (`data/raw/indofloods/*`): **Unchanged**.
- Milestone 2D.1 & 2E reports: **Unchanged**.
- No ML models trained; no features joined into `milestone_2d_1_regression_pairs.csv`; no missing rainfall zero-filled or interpolated; no synthetic data created.
