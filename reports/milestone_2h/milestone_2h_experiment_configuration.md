# Milestone 2H — Experiment Configuration

## 1. Target & Normalization

- **Target Variable:** `target_D1_exceedance = target_D1_max_wl - warning_level_m` (metres above/below station-specific CWC warning threshold).
- **Raw Water-Level Recovery:** `pred_D1_max_wl = pred_D1_exceedance + warning_level_m`.

## 2. Feature Groups (Strict `D` Water-Level & `D-1` Rainfall Cutoff)

- **Base Water-Level & Calendar Group (`NO_RAIN`, 6 numerical + station one-hot):**
  - `wl_exceedance_D` (`D_max_wl - warning_level_m`)
  - `wl_exceedance_D_m1` (`D_minus1_max_wl - warning_level_m`)
  - `D_to_D1_change`
  - `monsoon_flag`
  - `sin_doy`, `cos_doy` (`2π * day_of_year / 366`)
  - `station_label` (`OneHotEncoder(handle_unknown="ignore")`, pooled models only)
- **Compact Antecedent Rainfall Group (`WITH_RAIN_COMPACT`, primary ablation = `NO_RAIN` + 4 features):**
  - `rainfall_lag_1`, `rainfall_lag_2`, `rainfall_lag_3`, `rainfall_sum_7d`
- **Full Approved Rainfall Group (`WITH_RAIN_ALL9`, exploratory ablation = `NO_RAIN` + all 9 Milestone 2G features):**
  - `rainfall_lag_1`, `rainfall_lag_2`, `rainfall_lag_3`, `rainfall_lag_7`, `rainfall_sum_3d`, `rainfall_sum_7d`, `rainfall_mean_3d`, `rainfall_mean_7d`, `rainfall_max_7d`

## 3. Fixed Model Configurations (No Hyperparameter Tuning)

- **Experiment A — Persistence:** `pred_D1_exceedance = wl_exceedance_D`.
- **Experiment B — Ridge Regression:** `Ridge(alpha=10.0, random_state=42)` with training-fold-only `SimpleImputer(strategy="median")` and `StandardScaler()`.
- **Experiment C — Random Forest Regressor:** `RandomForestRegressor(n_estimators=200, max_depth=8, min_samples_leaf=5, min_samples_split=10, random_state=42, n_jobs=-1)` with training-fold-only `SimpleImputer(strategy="median")`.

## 4. Skill Score Definition

- **MAE-Based Persistence Skill Score:**

$$\text{SS}_{\text{MAE}} = 1 - \frac{\text{MAE}_{\text{model}}}{\text{MAE}_{\text{persistence}}}$$

Positive values indicate lower MAE than persistence; negative values indicate worse MAE than persistence.
