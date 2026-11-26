# Milestone 2H — Final Recommendation

## Answers to Required Evaluation Questions

1. **Did the models beat persistence?**
   - **On overall `ALL`-day MAE (`SS_MAE`):** **No.** Persistence achieved lower overall MAE in every fold (`SS_MAE` `-0.0765` to `-0.8482` in Strategy C; `-0.4124` to `-2.7374` in Strategy E).
   - **On overall `ALL`-day RMSE / NSE:** **Yes** in all 3 Strategy C folds (`RandomForest` RMSE `0.4006–0.7244 m` vs Persistence `0.5090–0.7992 m`).
   - **On High-Water subsets:** **Yes**, both Ridge and RandomForest beat Persistence on MAE and RMSE in all 3 Strategy C folds and Strategy E (`2024–2025`).
2. **Which models performed best on each primary station?**
   - **Anandpur:** `RandomForest (WITH_RAIN_COMPACT)` on `Fold 3` (`MAE 0.3779 m`, `SS_MAE +0.0402`, `NSE 0.4298`) and `Strategy E 2024–2025` high-water (`MAE 0.4891 m` vs Persistence `3.8375 m`).
   - **Jenapur & Jamshedpur:** **Persistence** (`Fold 3` MAE `0.1289 m` and `0.2231 m`), outperforming both Ridge and RandomForest.
   - **Jamsholaghat:** **Persistence** on overall `Fold 1` (`0.2202 m`) and `Fold 2` (`0.1304 m`); RandomForest improved only on the `n=1–2` high-water points.
3. **Did rainfall improve performance on matched evaluation samples?**
   - **Regime-dependent, not uniform.** Adding `WITH_RAIN_COMPACT` did not consistently improve `ALL`-day MAE over `NO_RAIN`, but consistently improved RandomForest MAE on high-water subsets (`Fold 1–3`, `Strategy E 2024–2025`) and Anandpur monsoon subsets.
4. **Were improvements consistent across chronological folds?**
   - **RMSE & High-Water MAE:** Consistently improved over Persistence across Strategy C Folds 1–3. **Overall MAE:** Consistently worse than Persistence across all folds.
5. **How did models perform on high-water and monsoon subsets?**
   - High-water MAE improved by `+7.6%` to `+51.5%` (Strategy C) and `+87.3%` (Strategy E 2024–2025, `n=4`), while `POOLED_PRIMARY` monsoon `ALL`-day MAE remained slightly worse than Persistence (`SS_MAE = -0.0735` in Fold 3) except at Anandpur (`+0.1618`).
6. **Which stations or folds were too data-poor for defensible conclusions?**
   - **Jamsholaghat Fold 3** (`0` test pairs), **High-Water Fold 2** (`n = 2`), **Jenapur & Jamshedpur High-Water** (`0` training pairs before Fold 3), and **Limited stations** (`Akhuapada`, `Rajghat`, `2014`-only).
7. **What are the limitations of the experiment?**
   - High-water scarcity (`14` Strategy C pairs), baseflow L2 mean-reversion penalty on overall MAE, `1,588`-day CWC gap, and unverified real-time CWC/IMD publication latency.
8. **Is further research justified?**
   - **Yes (research-only).** The high-water and monsoon-regime improvements at Anandpur warrant testing **regime-aware / L1-loss (MAE-optimized) or residual (`ΔWL = WL_{D+1} - WL_D`) target formulations** rather than predicting raw exceedance directly with MSE, so models do not sacrifice baseflow accuracy.
9. **What is the next scientifically appropriate milestone?**
   - **Milestone 2I / 3A (Pending User Approval):** Investigate **residual water-level change (`ΔWL`) prediction** and **MAE-loss / quantile regression** on the existing Strategy C + Strategy E folds (no new downloads required), and separately pursue **Mahanadi main-stem CWC data acquisition** to address the original Mahanadi basin gap.
