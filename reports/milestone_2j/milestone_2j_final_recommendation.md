# Milestone 2J — Final Recommendation

## Overall Decision

**`GO — TRANSITION TO SYSTEM DEVELOPMENT`**

*(This GO decision applies strictly to **Milestone 3 application engineering and system integration** — **not** to operational flood forecasting.)*

## Answers to Milestone 2J Closing Questions

1. **Is forecasting research sufficiently documented to proceed to application development?**
   - **Yes.** Milestones 2A–2I are fully audited, frozen with SHA-256 checksums (`59` files in `milestone_2j_checksum_manifest.csv`), and documented in `milestone_2j_research_history.md`.
2. **Which forecasting approaches are retained as experimental baselines?**
   - **Persistence (`pred_D1_max_wl = D_max_wl`)** as the principal reference benchmark; **`Residual_RF_MAE`** (`delta_WL`, `criterion="absolute_error"`) as the primary experimental ML candidate; **`Residual_Ridge`** as the linear comparative baseline; and **`WITH_RAIN_COMPACT`** (`D-1..D-7` catchment-weighted rainfall) as optional experimental inputs.
3. **Which approaches are not approved for operational use?**
   - **All models** are **`NO-GO` for operational forecasting**, and regression-threshold alerting (`pred_D1_max_wl > warning_level_m`) is **`NO-GO`** for `D2` next-day flood warning.
4. **Is the original Mahanadi classification objective preserved?**
   - **Yes.** It is formally preserved in `milestone_2j_mahanadi_research_status.md` as **`PRESERVED — CURRENTLY BLOCKED BY DATA AVAILABILITY`**.
5. **What data limitations remain?**
   - Only `1` confirmed Mahanadi gauge/event (`Naraj`, `2018-07-23`) in INDOFLOODS; `~1,588-day` CWC CKAN gap (`2014–2019`); scarce `D2` warning exceedances (`12` in Strategy C); unverified real-time CWC/IMD publication latency; and station heterogeneity (`Jenapur` degradation in Fold 3).
6. **What is the approved system architecture?**
   - Modular 6-component **FastAPI + SQLite/file-store + React/Leaflet** architecture (`Data Management`, `Forecasting Research`, `GIS Vulnerability`, `Evacuation Routing [OSMnx/NetworkX]`, `Emergency Resource Management`, and `Dashboard`).
7. **What should be implemented first?**
   - **Weeks 1–2:** Repository structure, FastAPI core, SQLite schemas, OpenAPI contracts, and ingestion of verified station/threshold/dataset tables.
8. **What are the three team members' proposed responsibilities?**
   - **Member A:** Data engineering, forecasting module, and FastAPI backend. **Member B:** GIS, spatial processing, and OSMnx/NetworkX evacuation routing. **Member C:** React/Leaflet dashboard and emergency resource management.
9. **What are the most important risks?**
   - Scarce flood events, unverified real-time latency, unavailable live road/shelter conditions, and 12-week integration schedule pressure (mitigated via explicit planning/research disclaimers, data-freshness indicators, and early API contracts).
10. **Is the project ready to proceed to Milestone 3?**
    - **Yes** — ready for Milestone 3 system development under explicit research/planning-estimate disclaimers.
