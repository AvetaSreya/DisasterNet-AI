# Milestone 2I — Integrity & Reproducibility Audit

| Check | Status | Details |
|---|---|---|
| `1_imd_8_files_unchanged` | **PASS** | 8/8 match Milestone 2F manifest |
| `2_milestone_2d1_daily_unchanged` | **PASS** | sha256=d45f0e34b429c265 |
| `3_milestone_2d1_pairs_unchanged` | **PASS** | sha256=9a193e0f0f4bee2e |
| `4_milestone_2g_pairs_unchanged` | **PASS** | sha256=10fe85c0db025238 |
| `5_matched_test_samples_all_models` | **PASS** | identical n_obs across Persistence, Ridge, RF_MSE, RF_MAE |
| `6_milestone_2h_reports_intact` | **PASS** | isolated in reports/milestone_2i/ |

- Raw CWC CSVs (`data/raw/cwc/*.csv`) and raw INDOFLOODS files (`data/raw/indofloods/*`): **Unchanged**.
- Preprocessing (`SimpleImputer`, `StandardScaler`, `OneHotEncoder`) fitted strictly on training folds only.
- Fixed seed `random_state = 42`; 3-day boundary embargo intact across all folds.

**Overall Integrity Status:** **PASS**
