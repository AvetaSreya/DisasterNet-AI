# Milestone 2I — Residual & MAE-Oriented Experiment Configuration

## 1. Residual Target Formulation

- **Target (`delta_WL`):** `delta_WL = target_D1_max_wl - D_max_wl`
- **Reconstructed Prediction:** `pred_D1_max_wl = D_max_wl + pred_delta_WL`
- **Error Spaces Reported:**
  - `nse_delta`: Nash–Sutcliffe Efficiency in `delta_WL` change space.
  - `mae_m`, `rmse_m`, `nse_wl`, `skill_score_mae`: Metrics in reconstructed next-day water-level space (`pred_D1_max_wl` vs `target_D1_max_wl`).

## 2. Models & Fixed Configurations

1. **Zero-Change Persistence (`Persistence`):** `pred_delta_WL = 0.0` (mathematically identical to `pred_D1_max_wl = D_max_wl`).
2. **Residual Ridge (`Residual_Ridge`):** `Ridge(alpha=10.0, random_state=42)` with training-fold-only `SimpleImputer(strategy="median")` + `StandardScaler()` + `OneHotEncoder(handle_unknown="ignore")` (pooled folds).
3. **Residual Random Forest MSE (`Residual_RF_MSE`):** `RandomForestRegressor(criterion="squared_error", n_estimators=200, max_depth=8, min_samples_leaf=5, min_samples_split=10, random_state=42, n_jobs=-1)`.
4. **Residual Random Forest MAE (`Residual_RF_MAE`):** `RandomForestRegressor(criterion="absolute_error", n_estimators=200, max_depth=8, min_samples_leaf=5, min_samples_split=10, random_state=42, n_jobs=-1)` (verified supported in `scikit-learn`).

## 3. Feature Groups & Preprocessing

- **`NO_RAIN`:** `wl_exceedance_D`, `wl_exceedance_D_m1`, `D_to_D1_change`, `monsoon_flag`, `sin_doy`, `cos_doy` (+ `station_label` one-hot in pooled folds).
- **`WITH_RAIN_COMPACT`:** `NO_RAIN` + `rainfall_lag_1`, `rainfall_lag_2`, `rainfall_lag_3`, `rainfall_sum_7d`.
- **`WITH_RAIN_ALL9_EXPLORATORY`:** `NO_RAIN` + all 9 Milestone 2G rainfall features.

## 4. Separate High-Water & Exceedance Definitions

- **D1 (High-Water Continuation):** `D_max_wl > warning_level_m` (strictly greater than).
- **D2 (Next-Day Warning Exceedance):** `target_D1_max_wl > warning_level_m` vs `pred_D1_max_wl > warning_level_m` (strictly greater than; threshold equality is not counted as exceedance).
