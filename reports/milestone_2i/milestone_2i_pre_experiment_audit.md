# Milestone 2I — Pre-Experiment Audit

- **Workspace:** `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet`
- **Python / scikit-learn:** `3.11.9` / `scikit-learn 1.6.1`
- **Source Dataset:** `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\processed\milestone_2g_regression_pairs_with_rainfall.csv` (`2991` rows, SHA-256 `10fe85c0db025238...`)
- **`RandomForestRegressor(criterion='absolute_error')` Supported:** **True**

## Verification Checks

1. **`D_to_D1_change == D_max_wl - D_minus1_max_wl` (no D+1 leakage):** **PASS** (max diff `0.000000`)
2. **Govindpur & Adityapur excluded:** **PASS**
3. **Strategy C & E fold counts match Milestone 2H (`3-day` embargo intact):** **PASS**
4. **D1 (`D_max_wl > warning_level_m`) vs D2 (`target_D1_max_wl > warning_level_m`) positive counts:**
   - Strategy C Pooled: Fold 1 (`D1=4, D2=4`), Fold 2 (`D1=2, D2=2`), Fold 3 (`D1=8, D2=8`)
   - Strategy E Anandpur: Val 2022–2023 (`D1=0, D2=0`), Test 2024–2025 (`D1=4, D2=3`)
   - *Note:* Because `D2` has only `14` positives across Strategy C (`4+2+8`) and `3` in Strategy E Test, classification metrics must be interpreted with extreme caution.
