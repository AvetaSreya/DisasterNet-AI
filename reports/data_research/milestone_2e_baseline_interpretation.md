# Milestone 2E — Persistence Baseline Reassessment & Metric Selection

## 1. Audit of Milestone 2D.1 Persistence Baseline

Inspecting [`milestone_2d_1_persistence_baseline.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/data_research/milestone_2d_1_persistence_baseline.csv):

- **Station-Specific Full-Dataset Performance:**
  - `Anandpur` (`n = 1,328`): `MAE = 0.1780 m`, `RMSE = 0.6929 m`, `NSE = 0.4661`
  - `Jamsholaghat` (`n = 366`): `MAE = 0.1468 m`, `RMSE = 0.6178 m`, `NSE = 0.4065`
  - `Jenapur` (`n = 566`): `MAE = 0.0365 m`, `RMSE = 0.1858 m`, `NSE = 0.8383`
  - `Jamshedpur` (`n = 597`): `MAE = 0.1554 m`, `RMSE = 0.4694 m`, `NSE = 0.7574`
- **High-Water / Flood-Period Collapse:** When filtered to pairs where `D_max_wl > warning_level_m` (`n = 22` pooled primary pairs), persistence errors increase **>20×**: `MAE = 3.2118 m`, `RMSE = 4.0451 m` (`Anandpur` high-water `MAE = 3.8693 m`, `RMSE = 4.5906 m`; `Jamsholaghat` `MAE = 3.5025 m`).
- **2020 Test Period:** `Anandpur` drops to `NSE = 0.0120` (`high-water MAE = 5.0000 m`), and `Jamsholaghat` (`n = 50`, pre-monsoon only) drops to `NSE = -1.0408`.

## 2. Why Pooled Raw-WL NSE (`0.9997`) Is Misleading

In `Pooled_Primary_RawWL`, `NSE = 0.9997` is an artifact of **between-station gauge-datum variance**: Jenapur sits near `~19 m` while Jamshedpur sits near `~116 m`. Because `SS_tot` is dominated by this `~100 m` static offset rather than day-to-day river variability, any trivial predictor looks near-perfect on raw pooled NSE.

Switching to **Warning-Exceedance Anomaly (`WL - warning_level_m`)** removes static datum offsets and lowers pooled persistence `NSE` from `0.9997` to **`0.8843`** — still slightly inflated by station-specific variance differences, which is why **per-station NSE** (`0.4065–0.8383`) is essential.

## 3. Recommended Primary Evaluation Criteria for Future Models

1. **Persistence Skill Score ($\text{SS}_{\text{pers}}$):** $1 - \text{MSE}_{\text{model}} / \text{MSE}_{\text{persistence}}$ computed **per station** and **during high-water / monsoon periods** ($\text{SS}_{\text{pers}} > 0$ required to prove skill over inertia).
2. **High-Water Subset MAE & RMSE** (pairs with `D_max_wl > warning_level_m` or `target_D1_max_wl > warning_level_m`).
3. **Per-Station NSE & Monsoon-Only RMSE** (using `target_D1_exceedance` for pooled diagnostics).
