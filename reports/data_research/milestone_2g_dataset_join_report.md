# Milestone 2G — Experimental Dataset Integration Report

- **Source Pairs (Unmodified):** `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\processed\milestone_2d_1_regression_pairs.csv` (`2991` rows, `22` columns)
- **Rainfall Features:** `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\processed\milestone_2g_rainfall_features.csv` (`2991` rows, `20` columns)
- **Output Experimental Dataset:** `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\processed\milestone_2g_regression_pairs_with_rainfall.csv` (`2991` rows, `40` columns)
- **Join Key:** `("station_label", "date_D")`, `validate="one_to_one"`, left join preserving all `2,991` source pairs.

## Verification Checks

- Row count preserved (`2,991 == 2,991`): **PASS**
- All `22` original columns preserved identically: **PASS**
- `date_D1 - date_D == 1 day` for all rows: **PASS**
- `target_D1_max_wl` unchanged: **PASS**
- Complete `rainfall_lag_1`: **2991 / 2991** (`100.0%`)
- Complete `rainfall_sum_3d` / `mean_3d`: **2991 / 2991** (`100.0%`)
- Complete `rainfall_sum_7d` / `mean_7d` / `max_7d`: **2991 / 2991** (`100.0%`)
