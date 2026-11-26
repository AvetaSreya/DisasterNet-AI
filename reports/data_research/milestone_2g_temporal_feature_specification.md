# Milestone 2G — Temporal Rainfall Feature Specification

## 1. Temporal Safety & Operational Uncertainty

- **Forecast Target:** `target_D1_max_wl` (calendar day `D+1` maximum water level).
- **Assumed Forecast Issue Time:** End of calendar day `D` (~23:59 IST).
- **IMD Observation Window:** Date `k` represents 24-hour accumulation from `08:30 IST` on `k-1` to `08:30 IST` on `k` (Pai et al., 2014).
- **Limitation:** Historical IMD Pune archives lack daily publication timestamps and real-time gridded feeds lack a documented daily release SLA. Therefore, all features below are **conservative research approximations** ending at **`D-1`**, **not** proven operationally leakage-free for real-time deployment.
- **Excluded:** `Rainfall D`, `Rainfall D+1`, and all INDOFLOODS post-event precipitation variables.

## 2. Constructed Feature Definitions (`milestone_2g_rainfall_features.csv`)

| Feature | Definition | Window (IST) | Completeness Rule |
|---|---|---|---|
| `rainfall_lag_1` | $R_{\text{catch}}(D-1)$ | `08:30` $D-2$ to `08:30` $D-1$ | Valid iff `valid_area_pct >= 95.0%` |
| `rainfall_lag_2` | $R_{\text{catch}}(D-2)$ | `08:30` $D-3$ to `08:30` $D-2$ | Valid iff `valid_area_pct >= 95.0%` |
| `rainfall_lag_3` | $R_{\text{catch}}(D-3)$ | `08:30` $D-4$ to `08:30` $D-3$ | Valid iff `valid_area_pct >= 95.0%` |
| `rainfall_lag_7` | $R_{\text{catch}}(D-7)$ | `08:30` $D-8$ to `08:30` $D-7$ | Valid iff `valid_area_pct >= 95.0%` |
| `rainfall_sum_3d` | $\sum_{k=1}^3 R_{\text{catch}}(D-k)$ | `08:30` $D-4$ to `08:30` $D-1$ | `NaN` unless all 3 days pass `>= 95.0%` |
| `rainfall_sum_7d` | $\sum_{k=1}^7 R_{\text{catch}}(D-k)$ | `08:30` $D-8$ to `08:30` $D-1$ | `NaN` unless all 7 days pass `>= 95.0%` |
| `rainfall_mean_3d` | `rainfall_sum_3d / 3` | `08:30` $D-4$ to `08:30` $D-1$ | Same as `rainfall_sum_3d` |
| `rainfall_mean_7d` | `rainfall_sum_7d / 7` | `08:30` $D-8$ to `08:30` $D-1$ | Same as `rainfall_sum_7d` |
| `rainfall_max_7d` | $\max_{k=1..7} R_{\text{catch}}(D-k)$ | `08:30` $D-8$ to `08:30` $D-1$ | Same as `rainfall_sum_7d` |
