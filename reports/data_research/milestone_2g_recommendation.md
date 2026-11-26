# Milestone 2G — Final Recommendation: Catchment-Weighted Rainfall Integration

## 1. Decisions

1. **Catchment Geometry & Spatial Alignment Quality:** **PASS / HIGH QUALITY** — All 6 INDOFLOODS catchment polygons are valid (`is_valid = True`, no geometry repairs required), projected cleanly to `EPSG:6933` (`8,571.9–35,952.2 km²`, `22–77` IMD grid cells), with `100.0%` grid-area coverage.
2. **Rainfall Grid Coverage Quality:** **PASS (100.0%)** — Across all `2,922` calendar days in the 8 verified IMD years (`17,532` station-days), every catchment achieves `100.0%` valid land-cell area (`80%`, `90%`, and `95%` thresholds are identical).
3. **Catchment-Weighted Rainfall Feature Validity:** **VALID FOR RESEARCH** — All 9 candidate features (`rainfall_lag_1`, `lag_2`, `lag_3`, `lag_7`, `sum_3d`, `sum_7d`, `mean_3d`, `mean_7d`, `max_7d`) are 100.0% complete (`2,991 / 2,991` pairs) with zero missing-to-zero substitution or interpolation.
4. **Temporal Feature Validity & Publication-Time Uncertainty:** **CONSERVATIVE RESEARCH APPROXIMATION ONLY** — Features end strictly at `D-1` (no `D` or `D+1` rainfall). Because historical IMD archives lack daily publication timestamps and real-time gridded SLA is undocumented, **operational real-time safety remains unverified**.
5. **Experimental Dataset Integration:** **COMPLETE & VERIFIED (8/8 integrity checks PASS)** — [`milestone_2g_regression_pairs_with_rainfall.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/data/processed/milestone_2g_regression_pairs_with_rainfall.csv) (`2,991` rows, `40` columns) preserves all Milestone 2D.1 columns and targets identically while leaving `milestone_2d_1_regression_pairs.csv` untouched.
6. **Readiness for Controlled Baseline Regression Experiments:** **READY FOR APPROVAL REQUEST (NOT YET APPROVED)** — The experimental dataset is complete and audited for **Milestone 3 / controlled research-only baseline experiments** under Milestone 2E's chronological protocols (Strategy C Rolling-Origin Expanding Window + Strategy E Anandpur 2014–2025). **Explicit user approval is required before training any model.**
7. **Remaining High-Water Evaluation Limitations:** Only `22` primary-station pairs exceed warning level (`D_max_wl > warning_level_m`), Jamshedpur has `0` high-water days, and Akhuapada has `warning == danger == 17.83 m`. Future experiments must prioritize **per-station Persistence Skill Score** and **high-water / monsoon subset RMSE/MAE**.

## 2. Reproducible Script Execution Order

1. `scripts/milestone_2g_task_a.py` — Verify workspace, 8 IMD checksums, catchment polygons, and source pairs.
2. `scripts/milestone_2g_task_bc.py` — Compute `EPSG:6933` catchment weights and daily catchment rainfall (`milestone_2g_daily_catchment_rainfall.csv`).
3. `scripts/milestone_2g_task_d.py` — Construct conservative `D-1..D-7` temporal rainfall features (`milestone_2g_rainfall_features.csv`).
4. `scripts/milestone_2g_task_e.py` — 1-to-1 join into `data/processed/milestone_2g_regression_pairs_with_rainfall.csv`.
5. `scripts/milestone_2g_task_f.py` — Feature coverage, threshold sensitivity, and descriptive nearest-cell comparison.
6. `scripts/milestone_2g_task_g.py` — Final non-modification and leakage integrity audit.
