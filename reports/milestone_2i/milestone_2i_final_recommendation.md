# Milestone 2I — Final Recommendation

## 1. Scientific Interpretation (Task H)

1. **Does residual prediction improve overall MAE vs. persistence?**
   - **Only when paired with MAE-oriented loss (`Residual_RF_MAE`), and not in all folds.** `Residual_RF_MAE` beat Persistence on overall MAE in `Fold 1` (`0.2059` vs `0.2071 m`, `SS_MAE +0.0060`), `Fold 2` (`0.0620` vs `0.0671 m`, `+0.0757`), and `Strategy E Test 2024–2025` (`0.2516` vs `0.2748 m`, `+0.0846`), but **failed** in `Fold 3` (`0.2610` vs `0.2519 m`, `-0.0362`) and `Strategy E Val` (`-0.0706`). `Residual_Ridge` and `Residual_RF_MSE` were worse than Persistence on overall MAE in all Strategy C folds.
2. **Does residual prediction improve RMSE?**
   - **In Folds 1, 2, and Strategy E, yes; in Fold 3, mixed.** `Residual_RF_MSE` improved `nse_delta` in `Fold 1` (`0.2254`), `Fold 2` (`0.3440`), `Strategy E Val` (`0.0599`), and `Strategy E Test` (`0.2762`), but degraded in `Fold 3` (`nse_delta = -0.0568` `NO_RAIN`, `-0.0504` `WITH_RAIN_COMPACT`) due to `Jenapur`. `Residual_Ridge` improved RMSE in all 3 Strategy C folds (`nse_delta = 0.0643–0.1534`).
3. **Does MAE-oriented regression improve ordinary daily prediction?**
   - **Yes.** Switching RF from `squared_error` to `absolute_error` consistently reduced overall `ALL`-day MAE across every fold and dataset (`Fold 1`: `0.2740 -> 0.2066 m`; `Fold 2`: `0.0681 -> 0.0620 m`; `Fold 3`: `0.2707 -> 0.2610 m`; `Strategy E Val`: `0.1326 -> 0.0899 m`; `Strategy E Test`: `0.2600 -> 0.2516 m`).
4. **Does it sacrifice high-water performance?**
   - **Slightly on `D1` continuation in Folds 1–2, yes.** On `D1_HIGH_WATER_CONT`, `Residual_RF_MSE` outperformed `Residual_RF_MAE` in `Fold 1` (`1.6564` vs `2.1080 m`), `Fold 2` (`2.7845` vs `3.5217 m`), and `Strategy E Test` (`1.3031` vs `1.4662 m`), because L1/median trees shrink extreme recession predictions less aggressively than L2 trees (or underpredict large drops).
5. **Does rainfall improve results on matched evaluation samples?**
   - **Marginal and inconsistent in Strategy C; modestly positive in Strategy E.** In `Fold 1–3`, `WITH_RAIN_COMPACT` changed `Residual_RF_MAE` `SS_MAE` by `-0.0034`, `+0.0033`, and `+0.0011` respectively (`~0.000–0.001 m`). In `Strategy E` (Anandpur-only), `WITH_RAIN_COMPACT` improved `Residual_RF_MAE` MAE in both `Val` (`0.1017 -> 0.0899 m`) and `Test` (`0.2521 -> 0.2516 m`), and `Residual_RF_MSE` in both `Val` (`0.1544 -> 0.1326 m`) and `Test` (`0.2772 -> 0.2600 m`).
6. **Are improvements consistent across chronological folds?**
   - **No.** Pooled improvements in Folds 1–2 did not hold in monsoon-heavy Fold 3.
7. **Which stations show improvement?**
   - **Anandpur** (`Fold 3 SS_MAE +0.0705`, `Strategy E Test +0.0846`) and **Jamshedpur** (`Fold 3 SS_MAE +0.0285`).
8. **Which stations remain persistence-dominated?**
   - **Jenapur** (`Fold 3 SS_MAE -0.5094`, `nse_delta -1.6693`) and **Jamsholaghat** (`Fold 1` & `Fold 2`).
9. **Can the model identify next-day warning exceedance (`D2`)?**
   - **No.** In `Fold 3` (`n_pos = 7`), Persistence achieved `Recall = 0.7143, F1 = 0.6667`, whereas all residual ML models dropped to `Recall = 0.1429–0.2857, F1 = 0.2222–0.3636`.
10. **Are there enough positive observations to make that conclusion defensible?**
    - **No.** Only `12` positive `D2` observations exist across Strategy C (`3 + 2 + 7`) and `3` in Strategy E Test; metrics are unstable.
11. **Does Strategy E provide additional evidence, or is it only Anandpur-specific?**
    - **Anandpur-specific exploratory evidence only** (same physical station `gauge-739`); it cannot establish multi-station or unseen-basin generalization.
12. **Is any model sufficiently better than persistence to justify additional complexity?**
    - **Not yet for pooled multi-station deployment.** Gains on overall MAE (`0–8%`) are small and fold-dependent, and `D2` exceedance recall is worse than Persistence.

## 2. Final Decisions

- **Overall Milestone 2I Outcome:** **CONDITIONAL GO** (evidence supports targeted single-station / station-specific research, not pooled complexity).
- **1. Residual Regression (`delta_WL`):** **CONDITIONAL GO** — Eliminated the baseflow L2 penalty seen in Milestone 2H and achieved positive `SS_MAE` in Folds 1, 2, Strategy E Test, and Anandpur/Jamshedpur Fold 3, but failed on Jenapur in Fold 3.
- **2. MAE-Oriented Regression (`criterion='absolute_error'`):** **CONDITIONAL GO** — Consistently beat MSE-RF on ordinary daily MAE across all folds, at a modest cost on `D1` high-water MAE.
- **3. Rainfall Feature Contribution:** **CONDITIONAL GO (Weak/Mixed)** — Modestly helped Anandpur (`Strategy E`), negligible effect in pooled Strategy C; `D-1` catchment averages alone may smooth localized storm peaks.
- **4. Next-Day Warning-Exceedance Evaluation (`D2`):** **NO-GO for regression-threshold alerting** — Underperformed Persistence in Fold 3 with only `12` total positive cases.
- **5. Operational Forecasting Readiness:** **NO-GO** — Unverified CWC/IMD publication latency, scarce flood events, and unvalidated unseen-basin transfer.
- **Original Mahanadi Flood-Onset Classification Objective:** Preserved separately as a distinct research objective (currently blocked by scarce Mahanadi main-stem CWC data).
