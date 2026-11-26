# Milestone 2J — Project Scope & Risk Register

## 1. Scope Boundaries (Mandatory vs. Optional)

- **Mandatory Core (Weeks 1–12):** FastAPI + SQLite backend; station monitoring & experimental `Persistence` / `Residual_RF_MAE` forecast visualization with uncertainty banners; study-area GIS & catchment layers; OSMnx/NetworkX evacuation routing (labelled as planning estimates); shelter/resource CRUD & basic allocation; React + Leaflet dashboard.
- **Optional Enhancements (Deferred unless core completes early):** Automated live telemetry polling, multi-criteria weighted routing beyond basic road-closure/distance penalties, Mahanadi India-WRIS data ingestion, advanced deep-learning models.

## 2. Risk Register

| Risk | Severity | Mitigation |
|---|---|---|
| **Limited Mahanadi observations** | High | Preserve Mahanadi classification objective separately; pursue India-WRIS main-stem downloads outside the critical path of the app build. |
| **Poor flood-event sample size** (`12` D2 positives) | High | Retain Persistence as principal benchmark; prohibit operational warning claims; display sample-size & uncertainty caveats in UI. |
| **CWC / IMD publication latency** | High | Label forecasts as offline research estimates; display explicit data-acquisition timestamps and freshness indicators in dashboard. |
| **Station-specific model behaviour** (`Jenapur` vs `Anandpur`) | Medium | Report and display per-station metrics rather than pooled raw-WL scores; expose station-level baseline comparisons. |
| **Incomplete GIS datasets** | Medium | Document exact geographic coverage (Baitarani, Brahmani–Baitarani, Subernarekha) and missing layers before Weeks 3–4. |
| **Unavailable live road conditions** | High | Label all evacuation routes as **planning estimates**; allow manual simulated road-blockage toggles for demonstration without claiming live passability. |
| **Unverified shelter availability** | Medium | Use verified facility records where available, timestamp all resource updates, and clearly mark demonstration/planning inventories. |
| **Limited 12-week schedule** | Medium | Lock API contracts in Weeks 1–2; prioritize a working end-to-end prototype over algorithmic complexity. |
| **Integration difficulties** | Medium | Use shared OpenAPI schemas and weekly integration checkpoints starting Week 4. |
