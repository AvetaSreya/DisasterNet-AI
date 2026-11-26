# Milestone 2J — Final Forecasting Baseline Selection

## B1. Principal Reference Benchmark: Persistence (`pred_D1_max_wl = D_max_wl`)

- **Status:** **RETAINED as Principal Reference Benchmark.**
- **Rationale:** Zero-change persistence (`pred_delta_WL = 0`) achieved the lowest overall `ALL`-day MAE in monsoon `Fold 3` (`0.2519 m`) and `Strategy E Val` (`0.0840 m`), and outperformed all ML models on `D2` next-day warning exceedance in `Fold 3` (`Recall = 0.7143`, `F1 = 0.6667`). Every future model must be benchmarked against persistence.

## B2. Experimental Forecasting Candidate: `Residual_RF_MAE`

- **Status:** **RETAINED as Experimental Research Candidate ONLY.**
- **Formulation:** Predict `delta_WL = target_D1_max_wl - D_max_wl` using `RandomForestRegressor(criterion="absolute_error", n_estimators=200, max_depth=8, min_samples_leaf=5, min_samples_split=10, random_state=42)` and reconstruct `pred_D1_max_wl = D_max_wl + pred_delta_WL`.
- **Evidence & Caveats:**
  - Achieved small overall MAE gains over persistence in `Fold 1` (`SS_MAE +0.0060`), `Fold 2` (`+0.0757`), `Strategy E Test` (`+0.0846`), and `Fold 3` at `Anandpur` (`+0.0705`) and `Jamshedpur` (`+0.0285`).
  - Failed to beat persistence in `Fold 3` overall (`SS_MAE -0.0362`) due to `Jenapur` (`-0.5094`).
  - **Not approved as a reliable operational forecasting model.**

## B3. Comparative Research Baseline: `Residual_Ridge`

- **Status:** **RETAINED as Comparative Linear Baseline.**
- **Evidence:** Improved `RMSE` / `nse_delta` across all 3 Strategy C folds (`nse_delta = 0.0643–0.1534`) and `D1` continuation in `Fold 3` (`SS_MAE +0.1946`), but consistently underperformed persistence on overall `ALL`-day MAE (`SS_MAE -0.1941` to `-0.7200`).

## B4. Rainfall Features (`WITH_RAIN_COMPACT`)

- **Status:** **RETAINED as Optional Experimental Inputs.**
- **Features:** `rainfall_lag_1`, `rainfall_lag_2`, `rainfall_lag_3`, `rainfall_sum_7d` (catchment-area-weighted, ending `D-1`).
- **Caveat:** Rainfall did **not** consistently improve pooled multi-station Strategy C predictions, showing only modest gains in single-station `Strategy E` (`Anandpur`).

## B5. Warning-Exceedance Evaluation (`D1` vs `D2`)

- **Status:** **NOT APPROVED as a flood-warning system.**
- **Strict Separation:**
  - **D1 (High-Water Continuation):** `D_max_wl > warning_level_m` (station already above warning on day `D`).
  - **D2 (Next-Day Warning Exceedance):** `target_D1_max_wl > warning_level_m`.
- Only **`12`** positive `D2` observations exist across all 3 Strategy C folds (`3 + 2 + 7`), and persistence outperformed residual ML models in `Fold 3`. Regression-threshold alerting cannot be claimed as reliable.

## B6. Operational Forecasting Decision

- **Decision:** **`OPERATIONAL_FORECASTING = NO_GO`**
- **Reasons:** (1) Scarce flood-event observations (`12` `D2` positives in Strategy C); (2) Unverified real-time CWC telemetry and IMD gridded rainfall publication latency; (3) Limited chronological coverage (`~1,588-day` gap); (4) No unseen-basin validation; (5) No reliable next-day warning-exceedance evidence.
