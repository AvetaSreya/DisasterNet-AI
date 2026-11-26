# Milestone 2H — Experimental Limitations

1. **Severe High-Water Sample Scarcity:** Only `14` high-water test pairs exist across all 3 Strategy C folds (`4` in Fold 1, `2` in Fold 2, `8` in Fold 3) plus `4` in Strategy E (`2024–2025`). Jamshedpur has `0` high-water days in the entire dataset; Jenapur has `0` high-water training pairs prior to Fold 3.
2. **Uneven Station Coverage:** Jamsholaghat ends on `2020-03-16` (`0` pairs in Fold 3). Only Anandpur extends to `2021–2025` (Strategy E).
3. **~1,588-Day CWC Gap (2014–2019):** Limits early folds to 2014 monsoon + partial 2019 records.
4. **Baseflow Inertia Dominates Overall MAE:** L2-trained models (`Ridge`, `RandomForest` with MSE) incur slight baseflow mean-reversion error (`0.07–0.31 m`), causing negative `SS_MAE` on `ALL` observations even while improving `RMSE` and high-water error.
5. **Unverified Operational Latency:** IMD rainfall features end at `D-1` as a research approximation; neither CWC telemetry nor IMD gridded rainfall has a verified real-time SLA.
6. **No Unseen-Basin Generalization:** All 4 primary stations lie in Baitarani (`Anandpur`, `Jenapur` via Brahmani-Baitarani) and Subernarekha (`Jamsholaghat`, `Jamshedpur`); results do not establish generalization to Mahanadi or other unseen basins.
