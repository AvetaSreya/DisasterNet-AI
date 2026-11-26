# Milestone 2H — Mandatory Pre-Experiment Audit

- **Workspace:** `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet`
- **Python / scikit-learn:** `3.11.9` / `scikit-learn 1.6.1` / `pandas 3.1.0` / `numpy 2.4.6`
- **2D.1 Pairs SHA-256:** `9a193e0f0f4bee2eee78c2d9a3bcb3cf61c73e852b698b06cdd2856ca17bb072` (`2991` rows, `22` cols)
- **2G Pairs SHA-256:** `10fe85c0db025238bf3e589aff26f41f2af5356684a417fad54857ee9f65e89d` (`2991` rows, `42` cols)

## Verification Checks

1. **Identical original rows & 22 non-rainfall columns:** **PASS**
2. **Warning-level exceedance normalization (`target_D1_max_wl - warning_level_m`):** **PASS** (max diff `0.000000` target, `0.000000` D_max_wl)
3. **Catchment polygon-grid intersection weights (`EPSG:6933`):** **PASS** (`crs_ok=True`, 6/6 valid polygons, 100.0% grid coverage)
4. **Conservative rainfall cutoff (`D-1`):** **PASS** (`rainfall_temporal_status = CONSERVATIVE_RESEARCH_APPROX_D_MINUS_1`; 0 `D` or `D+1` rainfall columns)
5. **All 2,991 pairs have 100% complete rainfall windows:** **PASS**

## Key Feasibility Observation

- In **Strategy C Fold 3** (`2020-07-04` to `2020-12-31`), **Jamsholaghat** has **`test_n = 0`** because Jamsholaghat's CWC record ends on `2020-03-16`.
- In **Strategy C Fold 2** (`2020-01-04` to `2020-06-30`), **Jamsholaghat** has `test_n = 47` (all pre-monsoon, `test_monsoon_n = 0`, `test_hw_n = 1`), and **Jenapur** has `test_hw_n = 0`.
- **High-water sample scarcity:** Across all 3 Strategy C folds combined, `test_hw_n` is only `14` pairs total (`0` at Jamshedpur). High-water metrics must therefore be treated as exploratory and highly uncertain.
