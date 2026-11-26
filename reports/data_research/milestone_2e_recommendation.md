# Milestone 2E — Final Recommendation: IMD Rainfall Feasibility & Validation Strategy

## 1. Direct Answers to Milestone 2E Questions

1. **Is the existing IMD 2020 file readable and usable?**
   - **Yes.** `D:\DisasterNet-AI\data\raw\imd\rain\2020.grd` (25,495,560 bytes, shape `366 × 129 × 135`, `0.25°`, `mm/day`, `-999.0` missing code) is intact, readable via `imdlib 0.4.0`, and overlaps all `280` unique `date_D` dates in 2020 (`839` CWC regression pairs).
2. **Which CWC stations can be spatially matched to IMD rainfall?**
   - **All 6 included stations** (Anandpur, Jamsholaghat, Jenapur, Jamshedpur, Akhuapada, Rajghat) lie inside the IMD grid (`4.81–13.55 km` to nearest cell centre, `366/366` valid 2020 days) **and** have valid INDOFLOODS catchment polygons (`8,572–35,952 km²`, `22–77` grid cells). **Catchment-area-weighted rainfall (Option C)** is recommended over nearest-cell rainfall because single-cell vs. catchment-weighted daily correlation drops to `r = 0.5879` at Jenapur.
3. **Which rainfall lags are safe under verified publication timing?**
   - **None are operationally verified**, because IMD Pune historical archives lack daily publication timestamps and real-time gridded feeds lack a guaranteed daily release SLA. For **offline research**, lags ending at **`D-1`** (`D-1`, `D-2`, `D-3`, `cum_3d`, `cum_7d`) are a conservative research approximation, while **`Rainfall D`** and **INDOFLOODS post-event precipitation** are strictly excluded.
4. **How many CWC pairs retain complete rainfall features?**
   - With **existing 2020 IMD data only:** **`813 / 2,857`** primary pairs (`28.46%`; `71.54%` lost).
   - With **proposed `2014, 2019, 2021–2024` archive acquisition:** **`2,798 / 2,857`** primary pairs (`97.93%`; only `59` pairs in 2025 lost), or **`2,932 / 2,991`** (`98.03%`) across all 6 stations.
   - With **`2025` also acquired** (if finalized/available): **`2,857 / 2,857`** (`100%`).
5. **Is acquiring 2014–2025 IMD rainfall justified?**
   - **Yes — specifically the needed years (`2014`, `2019`, `2021–2024`, plus `2025` if available, ~7 files / ~175 MB total)** rather than blind multi-decade downloads. Without these years, `71.54%` of primary pairs cannot receive rainfall features.
6. **Which validation strategy is most defensible?**
   - **Strategy C (Rolling-Origin Expanding Window over `2014–2020`)** for multi-station evaluation (final fold: `1,712` train / `373` test pairs, `3` monsoon seasons, `15` train / `10` test high-water pairs, `3-day` embargo), paired with **Strategy E (Exploratory Anandpur `2014–2025`)** for single-station multi-year evaluation (`719` train / `331` val / `275` test).
7. **Is the existing persistence baseline a sufficient comparator?**
   - **Partially.** Persistence is necessary, but **pooled raw-WL NSE (`0.9997`) is misleading** due to datum differences. Future models must be judged against **per-station Persistence Skill Score ($\text{SS}_{\text{pers}} > 0$)** and **high-water MAE/RMSE** (where persistence degrades to `3.2118 m` MAE / `4.0451 m` RMSE).
8. **What are the remaining scientific limitations?**
   - Unverified real-time IMD gridded latency; ~1,588-day CWC gap (`2014–2019`); scarce high-water pairs (`22` primary pairs total); `0` high-water days at Jamshedpur; `warning == danger == 17.83 m` metadata anomaly at Akhuapada.
9. **Is the regression dataset ready for a model-training approval request?**
   - **NO-GO for immediate training.** The water-level table is finalized, but `71.54%` of primary pairs lack IMD rainfall features until the missing IMD years are acquired and joined.
10. **What exact additional work is needed before training?**
    - (1) User approval to download IMD `0.25°` rainfall for `2014, 2019, 2021–2024` (and check `2025`); (2) Compute catchment-area-weighted leakage-safe rainfall features (`D-1` to `D-7`) and join to a new feature-enriched dataset (leaving `milestone_2d_1_regression_pairs.csv` unmodified); (3) Request explicit model-training approval.

## 2. Separate Scope Conclusions

- **Research Next-Day Water-Level Prediction:** **CONDITIONAL GO** once `2014, 2019, 2021–2024` IMD rainfall is acquired and joined using Strategy C + Strategy E.
- **Operational Next-Day Forecasting:** **NO-GO** — neither CWC telemetry latency nor IMD real-time gridded rainfall latency has a verified operational SLA.
- **High-Water / Flood-Period Forecasting:** **SEVERELY CONSTRAINED** (`22` primary high-water pairs total across 4 stations); requires evaluating skill explicitly on high-water subsets rather than overall baseflow MAE.
