# Milestone 2H — Model Comparison & Rainfall Ablation Summary

## 1. Pooled Primary Stations (Strategy C, Rolling-Origin 2014–2020)

| Fold | Model | Feature Set | $N$ | MAE (m) | RMSE (m) | NSE (Exceedance) | $\text{SS}_{\text{MAE}}$ vs Persistence |
|---|---|---|---:|---:|---:|---:|---:|
| `Fold_1_2019Q4` | Persistence | `BASELINE` | 382 | **0.2071** | 0.5621 | 0.8847 | 0.0000 |
| `Fold_1_2019Q4` | Ridge | `NO_RAIN` | 382 | 0.2788 | 0.5218 | 0.9006 | -0.3460 |
| `Fold_1_2019Q4` | RandomForest | `NO_RAIN` | 382 | 0.2408 | **0.5051** | **0.9069** | -0.1629 |
| `Fold_1_2019Q4` | Ridge | `WITH_RAIN_COMPACT` | 382 | 0.2907 | 0.5326 | 0.8964 | -0.4037 |
| `Fold_1_2019Q4` | RandomForest | `WITH_RAIN_COMPACT` | 382 | 0.2727 | 0.5202 | 0.9012 | -0.3167 |
| `Fold_2_2020H1` | Persistence | `BASELINE` | 445 | **0.0671** | 0.5090 | 0.9155 | 0.0000 |
| `Fold_2_2020H1` | Ridge | `NO_RAIN` | 445 | 0.1232 | 0.4825 | 0.9241 | -0.8353 |
| `Fold_2_2020H1` | RandomForest | `NO_RAIN` | 445 | 0.0722 | 0.4047 | 0.9466 | -0.0765 |
| `Fold_2_2020H1` | Ridge | `WITH_RAIN_COMPACT` | 445 | 0.1240 | 0.4888 | 0.9221 | -0.8482 |
| `Fold_2_2020H1` | RandomForest | `WITH_RAIN_COMPACT` | 445 | 0.0767 | **0.4006** | **0.9477** | -0.1426 |
| `Fold_3_2020H2` | Persistence | `BASELINE` | 373 | **0.2519** | 0.7992 | 0.8232 | 0.0000 |
| `Fold_3_2020H2` | Ridge | `NO_RAIN` | 373 | 0.3154 | 0.7466 | 0.8457 | -0.2523 |
| `Fold_3_2020H2` | RandomForest | `NO_RAIN` | 373 | 0.2987 | **0.7228** | **0.8554** | -0.1858 |
| `Fold_3_2020H2` | Ridge | `WITH_RAIN_COMPACT` | 373 | 0.3153 | 0.7447 | 0.8465 | -0.2518 |
| `Fold_3_2020H2` | RandomForest | `WITH_RAIN_COMPACT` | 373 | 0.2957 | 0.7244 | 0.8547 | -0.1738 |

## 2. High-Water Subset (`D_max_wl > warning_level_m`) — Highly Uncertain ($N = 14$ Strategy C + $4$ Strategy E)

| Fold | Persistence MAE / RMSE (m) | RF `NO_RAIN` MAE / RMSE ($\text{SS}_{\text{MAE}}$) | RF `WITH_RAIN_COMPACT` MAE / RMSE ($\text{SS}_{\text{MAE}}$) | $N$ |
|---|---|---|---|---:|
| `Fold_1_2019Q4` | 2.9525 / 3.2628 | 1.6295 / 1.8433 (+0.4481) | **1.5333 / 1.7564 (+0.4807)** | 4 |
| `Fold_2_2020H1` | 5.2800 / 5.2809 | 2.6008 / 2.6048 (+0.5074) | **2.5602 / 2.5728 (+0.5151)** | 2 |
| `Fold_3_2020H2` | 2.7875 / 4.2283 | 2.7081 / **3.4401** (+0.0285) | **2.5750** / 3.4554 (+0.0763) | 8 |
| `Strategy_E_Test_2024_2025` (Anandpur) | 3.8375 / 4.4462 | 0.9711 / 1.0402 (+0.7469) | **0.4891 / 0.5842 (+0.8725)** | 4 |

## 3. Key Analytical Findings

1. **MAE vs. RMSE Divergence:** Persistence achieves lower **overall MAE** than Ridge and RandomForest across all folds because ~90% of days are low-flow baseflow where stage changes $< 0.05$ m/day. Conversely, RandomForest achieves lower **overall RMSE** and higher **NSE** in all 3 Strategy C folds because it avoids Persistence's 3–5 m/day errors during flood recession/rise.
2. **Per-Station Asymmetry:** In Fold 3 (`2020H2`), RandomForest `WITH_RAIN_COMPACT` beats Persistence on Anandpur (`MAE 0.3779 m` vs `0.3937 m`, `SS_MAE = +0.0402`, `NSE 0.4298` vs `0.1170`), whereas on **Jenapur** (`0.1998 m` vs `0.1289 m`) and **Jamshedpur** (`0.3000 m` vs `0.2231 m`), **Persistence beats both ML models** (`train_hw_n = 0` for both stations).
3. **Rainfall Ablation:** Adding `WITH_RAIN_COMPACT` does **not** consistently improve overall `ALL`-day MAE over `NO_RAIN`, but improves RandomForest MAE on every high-water subset (`Fold 1–3` and `Strategy E 2024–2025`) and on Anandpur monsoon subsets (`Fold 3` and `Strategy E 2024–2025`). Because high-water sample counts are tiny (`n = 2–8`), this signal is promising but **not statistically conclusive**.
