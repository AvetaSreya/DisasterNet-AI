# Milestone 2D.1 — Daily Aggregation Coverage Policy Recommendation

## 1. Purpose

Daily maximum water level (`daily_max_wl_m`) is computed from approximately hourly CWC telemetry after observation-level QC. Because sparse days (e.g., 1–3 readings) can miss the true diurnal or flood-wave peak while overly strict thresholds discard scarce high-water days, five coverage policies were evaluated across all 6 included stations in [`milestone_2d_1_aggregation_coverage_comparison.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/data_research/milestone_2d_1_aggregation_coverage_comparison.csv).

## 2. Policy Comparison Summary

Note: `ge_75pct_24` (≥75% of 24 expected hourly readings) is numerically identical to `ge_18_obs` (≥18 observations/day).

| Station | `ge_1_obs` Days (Pairs) | `ge_12_obs` Days (Pairs, Retention) | `ge_18_obs` / `75%` Days (Pairs, Retention) | `ge_20_obs` Days (Pairs, Retention) | High-Water Days (`≥1` → `≥12` → `≥18`) |
|---|---:|---:|---:|---:|---:|
| **Anandpur** (primary) | 1,779 (1,652) | 1,476 (1,328, 82.97%) | 1,234 (1,057, 69.36%) | 1,111 (917, 62.45%) | 20 → 15 → 10 |
| **Jamsholaghat** (primary) | 408 (389) | 392 (366, 96.08%) | 372 (340, 91.18%) | 356 (323, 87.25%) | 4 → 4 → 4 |
| **Jenapur** (primary) | 663 (637) | 615 (566, 92.76%) | 552 (496, 83.26%) | 515 (453, 77.68%) | 4 → 4 → 4 |
| **Jamshedpur** (primary) | 664 (639) | 631 (597, 95.03%) | 589 (542, 88.70%) | 556 (503, 83.73%) | 0 → 0 → 0 |
| **Akhuapada** (limited) | 78 (72) | 77 (70, 98.72%) | 76 (68, 97.44%) | 74 (67, 94.87%) | 10 → 9 → 9 |
| **Rajghat** (limited) | 77 (70) | 73 (64, 94.81%) | 71 (64, 92.21%) | 70 (63, 90.91%) | 4 → 4 → 4 |

## 3. Recommendation

- **Primary Coverage Policy: `ge_12_obs` (≥ 12 valid hourly observations per calendar day, ≥ 50% diurnal coverage).**
  - Retains **82.97%–96.08%** of QC-valid days across the four primary stations (**2,857** total primary-station next-day pairs; **2,991** including Akhuapada and Rajghat).
  - Avoids estimating daily maximums from sparse 1–11 observation days that systematically under-sample peak stage.
  - Preserves **15 of 20** high-water days at Anandpur and **100%** (4/4 each) at Jamsholaghat, Jenapur, and Rajghat, whereas `ge_18_obs` (`75%`) discards half (10/20) of Anandpur's high-water days and drops Anandpur retention to 69.36%.
- **Sensitivity Policy: `ge_1_obs` (≥ 1 valid observation per day).**
  - Retained in the daily dataset via `policy_pass_1obs` so downstream sensitivity checks can quantify the effect of sparse-day inclusion.
