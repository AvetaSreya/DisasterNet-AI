# Milestone 2E — Leakage-Safe Rainfall Feature Specification

## 1. Forecast Issuance Context & Temporal Safety Rule

- **Target:** `target_D1_max_wl` (or `target_D1_exceedance`) on calendar day `D+1`.
- **Issuance Cutoff:** End of calendar day `D` (~23:59 IST).
- **Verified Observation Convention:** IMD rainfall labelled `k` is the 24-hour accumulation from `08:30 IST` on `k-1` to `08:30 IST` on `k`.
- **Publication-Timing Constraint:** Because IMD Pune does not publish historical daily publication timestamps or a guaranteed same-day SLA for gridded rainfall, **no IMD gridded rainfall lag is operationally verified**. Accordingly:
  - `Rainfall D` (`08:30 IST D-1` to `08:30 IST D`) is **excluded** to prevent unverified same-day operational leakage.
  - Features ending at **`D-1`** (`08:30 IST D-2` to `08:30 IST D-1`) are designated as a **conservative research approximation** (and an even stricter **`D-2`-cutoff** variant is documented for sensitivity).
- **Prohibited Variables:** `Rainfall D`, `Rainfall D+1`, and all **INDOFLOODS post-event precipitation variables** (`precipitation_variables_indofloods.csv`, e.g., event-total or peak-window rainfall) are strictly prohibited.

## 2. Candidate Leakage-Safe Rainfall Feature Set (Research Approximation)

All features below are computed from **Catchment-Area-Weighted IMD $0.25^\circ$ Rainfall** (`R_catch(k)` in mm/day, Option C from Task C), with optional local gauge-cell (`R_local(k)`, Option A) comparison:

| Feature Name | Definition | Accumulation Window (IST) | Justification | Missing-Data Rule |
|---|---|---|---|---|
| `rain_catch_D_m1` | $R_{\text{catch}}(D-1)$ | `08:30` $D-2$ to `08:30` $D-1$ | Most recent conservative daily catchment rainfall | `NaN` if missing (never zero-fill) |
| `rain_catch_D_m2` | $R_{\text{catch}}(D-2)$ | `08:30` $D-3$ to `08:30` $D-2$ | Routing delay for 8,500–36,000 km² basins (1–2 day concentration time) | `NaN` if missing |
| `rain_catch_D_m3` | $R_{\text{catch}}(D-3)$ | `08:30` $D-4$ to `08:30` $D-3$ | Multi-day recession / routing tail | `NaN` if missing |
| `rain_catch_cum_3d` | $\sum_{k=1}^{3} R_{\text{catch}}(D-k)$ | `08:30` $D-4$ to `08:30` $D-1$ | Short-term storm volume driving flood peaks | `NaN` if any day in window missing |
| `rain_catch_cum_7d` | $\sum_{k=1}^{7} R_{\text{catch}}(D-k)$ | `08:30` $D-8$ to `08:30` $D-1$ | Antecedent soil-moisture / catchment wetness index (API proxy) | `NaN` if any day in window missing |
| `rain_catch_mean_7d` | $\frac{1}{7}\sum_{k=1}^{7} R_{\text{catch}}(D-k)$ | `08:30` $D-8$ to `08:30` $D-1$ | Equivalent to `cum_7d / 7` (choose one to avoid collinearity in linear models) | `NaN` if any day in window missing |
| `rain_catch_api_7d` | $\sum_{k=1}^{7} 0.85^{k-1} R_{\text{catch}}(D-k)$ | `08:30` $D-8$ to `08:30` $D-1$ | Exponentially decayed antecedent precipitation index | `NaN` if any day in window missing |

### Rainfall Climatology Anomalies — Deferred

Computing day-of-year rainfall climatology anomalies requires multi-decade training-only climatology (e.g., 1981–2013 IMD archive) computed strictly prior to 2014. Because only `2020.grd` is currently on disk, climatology anomalies are **not** included until historical pre-2014 IMD years are acquired.
