# Milestone 2I — Experimental Limitations

1. **Tiny Next-Day Warning-Exceedance Sample (`D2`):** Only `12` positive exceedance observations exist across all 3 Strategy C folds (`3` in Fold 1, `2` in Fold 2, `7` in Fold 3) plus `3` in Strategy E Test (`2024–2025`). Binary classification metrics (`precision`, `recall`, `F1`) are therefore statistically unstable.
2. **Mean-Reversion Suppresses Exceedance Recall:** Regression models trained on overall MAE/MSE predict negative `delta_WL` when `D_max_wl` is elevated, pulling reconstructed `pred_D1_max_wl` below `warning_level_m` and causing high false negatives in `Fold 3` (`Recall = 0.1429–0.2857` vs Persistence `0.7143`).
3. **Pooled Station Heterogeneity (`Jenapur` Failure):** In `Fold 3`, `Jenapur` (`35,952 km²`, `0` prior high-water training pairs) suffered severe degradation (`SS_MAE = -0.5094` to `-0.7133`, `nse_delta = -1.67` to `-2.17`) under pooled residual RF, dragging down pooled Fold 3 metrics despite positive skill at `Anandpur` (`+0.0705`) and `Jamshedpur` (`+0.0285`).
4. **Uneven Station Coverage & 1,588-Day Gap:** Jamsholaghat has `0` test pairs in Fold 3; only Anandpur extends to `2021–2025`.
5. **Unverified Operational Latency:** IMD rainfall lags end at `D-1` as a research approximation without verified real-time publication SLAs.
