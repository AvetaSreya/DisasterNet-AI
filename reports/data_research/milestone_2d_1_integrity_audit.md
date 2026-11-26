# Milestone 2D.1 — Dataset Integrity Audit

Audited file: `data/processed/milestone_2d_1_regression_pairs.csv` (2991 rows, 22 columns).

| Check | Status | Details |
|---|---|---|
| `1_no_duplicate_pairs` | **PASS** | duplicates=0 |
| `2_no_nan_core_cols` | **PASS** | nan_count=0 |
| `3_strict_consecutive_days` | **PASS** | non_consecutive_rows=0 |
| `4_target_plausible_range` | **PASS** | out_of_range_rows=0 |
| `5_feature_plausible_range` | **PASS** | out_of_range_rows=0 |
| `6_excluded_stations_absent` | **PASS** | excluded_station_rows=0 |
| `7_all_dates_pass_12obs` | **PASS** | non_passing_date_refs=0 |
| `8_anandpur_boundary_lag_exact` | **PASS** | 2021-01-01=33.52, pair_D_minus1=33.52 |
| `9_lags_within_station_only` | **PASS** | lag_mismatch_rows=0 |
| `10_no_zero_wl_values` | **PASS** | zero_or_neg_wl_cells=0 |

## Machine-Readable Summary

```json
{
  "total_pairs": 2991,
  "checks_total": 10,
  "checks_passed": 10,
  "overall_status": "PASS"
}
```
