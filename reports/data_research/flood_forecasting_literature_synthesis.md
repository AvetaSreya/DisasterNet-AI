# Flood Forecasting Literature Synthesis
## DisasterNet AI — Research-Informed Label Strategy Assessment
**Date:** 2026-11-17

> **Note on citations:** Publication details and findings below are based on web-verified sources. DOIs are listed for independent verification. DisasterNet AI project findings are clearly distinguished from paper findings.

---

## Paper 1 — INDOFLOODS database

**Full citation:** Kuntla, S. K., & Saharia, M. (2025). INDOFLOODS: A Comprehensive Database for Flood Events in India Enhanced with Catchment Attributes. *Bulletin of the American Meteorological Society*. DOI: [10.1175/BAMS-D-24-0008.1](https://doi.org/10.1175/BAMS-D-24-0008.1)

**Research question:** Can a large-sample, standardized observational flood database for India be constructed by merging long-term gauge station records with officially designated hydrological thresholds and catchment attributes?

**Data and target formulation:**
- Approximately 7,500 historical riverine flood events at 214 gauging stations across India.
- Events defined by exceedance of station-specific warning or danger water levels.
- Event records include: start date, end date, peak flood level, peak discharge, event duration, time to peak, recession time, flood volume.
- Dataset enriched with catchment attributes (geomorphology, climate, soil, land cover, lithology, anthropogenic factors).
- EventID format: `INDOFLOODS-gauge-{StationID}-{EventIndex}`.

**Methodological findings relevant to DisasterNet AI:**
1. Event start and end dates are daily-precision calendar dates, not sub-daily timestamps. The exact hour of threshold crossing is not recorded in the public release.
2. Warning and danger levels (`Warning Level`, `Danger Level` in `metadata_indofloods.csv`) are the officially designated thresholds used to delineate event boundaries.
3. The database provides catchment-level precipitation variables (`precipitation_variables_indofloods.csv`) for each event — but these are event-window aggregates and **cannot be used as forecast features** without temporal leakage (they aggregate rainfall over the event period that includes and follows the event start).
4. 59 of 214 gauges have metadata but zero event records — indicating incomplete reporting or stations with no exceedance of threshold during the record period.
5. INDOFLOODS is the first standardized national flood database for India — no cross-reference to CWC CKAN station IDs is provided in the public release.

**Limitations noted in source:**
- Coverage is concentrated in regions with operational CWC or state flood-monitoring infrastructure; data-sparse regions are under-represented.
- Station record periods vary; many gauges have records ending before 2020.

**Project decision informed:**
- Confirms event definition: threshold-exceedance periods at a specific gauge.
- Confirms that `precipitation_variables_indofloods.csv` is permanently excluded from features (temporal leakage — confirmed in Milestone 2B leakage audit).
- Explains why 59 gauges have no events (not data errors).
- Confirms that pre-2014 events are legitimate historical flood records; the gap in CWC coverage is a CWC CKAN limitation, not an INDOFLOODS error.

---

## Paper 2 — ML applications for short-term flood forecasting

**Full citation:** Asif, M., Kuglitsch, M. M., Pelivan, I., & Albano, R. (2025). Review and Intercomparison of Machine Learning Applications for Short-term Flood Forecasting. *Water Resources Management*, 39, 1971–1991. DOI: [10.1007/s11269-025-04093-x](https://doi.org/10.1007/s11269-025-04093-x)

**Research question:** Which ML methods and lead times produce the most reliable short-term flood forecasts, based on 94 peer-reviewed papers published 2001–2023?

**Data and target formulation:**
- Review of 94 studies covering lead times of 1–6 h, 6–12 h, 12–24 h, and 24–48 h.
- Targets are predominantly water-level or discharge time series (regression) or binary flood/no-flood classification.
- SWOT analysis across model families: Random Forest, LSTM, ANN, ANFIS, CNN, SVM, hybrids.

**Methodological findings relevant to DisasterNet AI:**
1. At **12–24 hour lead times** (closest to DisasterNet's daily next-day target), SVM, hybrid models, and Random Forest perform best.
2. At **24–48 hour lead times** (next-calendar-day), hybrid models and Random Forest consistently outperform others.
3. **Hybridization** (combining ML algorithms or integrating pre-processing/decomposition) consistently improves accuracy across all lead times.
4. Most reviewed studies use regression (water level or discharge) rather than binary onset classification — this is consistent with the data availability in this project.
5. Very few reviewed studies operate in a data-sparse regime comparable to DisasterNet AI (5 onset positives). The reviewed studies generally have years of continuous observations.

**Limitations noted in source:**
- Most reviewed studies are from China (~38%) or data-rich environments; findings may not generalize to India's sparse-data context.
- Operational deployability is often not assessed; most studies remain research demonstrations.

**Project decision informed:**
- Supports regression (Target C) as the standard scientifically-validated approach for 24–48 h lead times.
- Confirms Random Forest is a viable architecture at this lead time — but only once sufficient training data exists.
- Supports hybrid models as a direction for future milestones (e.g., RF + WL trend features).
- **Does not support onset classification (Target A) with 5 positives** — no reviewed study operates at this scale.

---

## Paper 3 — Rare event prediction survey

**Full citation:** Shyalika, C., Wickramarachchi, R., & Sheth, A. (2023). A Comprehensive Survey on Rare Event Prediction. arXiv:2309.11356. (Subsequently published in *ACM Computing Surveys*.)

**Research question:** How do class imbalance and extreme data rarity affect machine learning pipelines, and what methods exist to handle rare event prediction across domains?

**Data and target formulation:**
- Review of 73 datasets across numerical, image, text, and audio modalities.
- Datasets classified by rarity level: extremely rare (<1%), very rare (1–5%), moderately rare (5–20%).
- Methods reviewed: resampling (SMOTE, ADASYN, undersampling), cost-sensitive learning, one-class learning, threshold adjustment, ensemble methods.

**Methodological findings relevant to DisasterNet AI:**
1. **Standard classifiers collapse to trivial majority-class prediction** when positive class frequency falls below ~1–5% without corrective strategy.
2. With 5 positives in 1,870 total samples, the positive rate is **0.27%** — classified as "extremely rare" under this taxonomy. This is at the extreme low end of the survey's dataset coverage.
3. **SMOTE and synthetic oversampling** are explicitly noted as unreliable when the number of genuine minority-class examples is very small (insufficient neighbourhood structure for interpolation). This project's restriction against SMOTE is scientifically well-founded.
4. The survey identifies **one-class learning** (anomaly detection) as more appropriate than binary classification when genuine positive examples are very few.
5. **Evaluation trap**: with 0.27% positive rate, a classifier that always predicts 0 achieves 99.73% accuracy. Precision, recall, and F1 must be reported per class; overall accuracy is meaningless.

**Limitations noted in source:**
- Survey covers rare events broadly (industrial faults, medical events, cybersecurity); hydrological flood specifics are not addressed.
- Recommended minimum positive-class sample size is domain-dependent; no universal threshold is provided.

**Project decision informed:**
- **Provides the clearest scientific justification for the NO-GO training decision**: 5 positives at 0.27% prevalence is in the "extremely rare" regime where standard classifiers cannot be reliably trained.
- Confirms that SMOTE restriction is correct.
- Suggests that if positives are increased to ~40 (India-WRIS path), one-class or cost-sensitive methods should be evaluated alongside standard classifiers.
- **Minimum viable positive count for DisasterNet AI planning criterion**: Given 3 stations and event-grouped cross-validation needs, a **minimum of ~20 positives** (planning criterion, not a statistical universal rule) would allow at minimum a leave-one-event-out evaluation with 5+ events per station or a 5-fold event-grouped CV. This is a project planning criterion derived from the validation design requirements, not a statistical law.

---

## Paper 4 — ML hydrological models for flash floods

**Full citation:** Santos, L. B. L., Escobar-Silva, E. V., Satolo, L. F., Oyarzabal, R. S., Diniz, M. M., Negri, R. G., Lima, G. R. T., et al. (2025). Machine learning-based hydrological models for flash floods: a systematic literature review. *Smart Construction and Sustainable Cities*, 3, 21. DOI: [10.1007/s44268-025-00071-9](https://doi.org/10.1007/s44268-025-00071-9)

**Research question:** What is the state of ML for high-temporal-resolution (< 6 hours) flash flood forecasting?

**Data and target formulation:**
- PRISMA-based review of 1,200+ papers, filtered to forecasting studies (not post-disaster assessment) with < 6 h resolution.
- Dominant inputs: rainfall, discharge, water level (often combined).
- Dominant models: LSTM (~60% of studies).

**Methodological findings relevant to DisasterNet AI:**
1. **LSTM dominates** at sub-daily lead times. For daily (24 h+) targets, simpler models are competitive.
2. **Only ~10% of reviewed studies provide open data** — reproducibility crisis in flood ML. INDOFLOODS + CWC CKAN is comparatively transparent.
3. No single model consistently outperforms all others; performance is highly region- and data-specific.
4. Studies using exclusively rainfall as input underperform against studies combining rainfall with discharge or water level observations.
5. The review focuses on **flash floods** (< 6 h resolution); DisasterNet AI's daily target is a different problem class (riverine, slower responding).

**Limitations noted in source:**
- Geographic bias toward China (38% of studies); Indian sub-continent is underrepresented.
- Benchmarking is difficult due to low data availability and varying evaluation protocols.

**Project decision informed:**
- Confirms that daily (24+ h) targets are less studied than sub-daily flash flood forecasting — DisasterNet AI is in a less crowded but equally valid research space.
- Confirms LSTM as a viable architecture for a future model milestone (not currently approved).
- Reinforces the importance of water-level observations alongside (or instead of) rainfall data — consistent with this project's regression-first strategy.

---

## Paper 5 — Data quality and uncertainty in flood prediction

**Full citation:** Yu, J., Li, Y., Huang, X., & Ye, X. (2025). Data quality and uncertainty issues in flood prediction: a systematic review. *International Journal of Digital Earth*, 18(1). DOI: [10.1080/17538947.2025.2495738](https://doi.org/10.1080/17538947.2025.2495738)

**Research question:** How do data quality problems and uncertainty propagate through flood prediction systems, and what mitigation strategies exist?

**Data and target formulation:**
- Systematic review of flood prediction literature focusing on data quality dimensions: completeness, consistency, accuracy, and temporal coverage.
- Key input data types: hydrological/rainfall records, topographic data, infrastructure characteristics.

**Methodological findings relevant to DisasterNet AI:**
1. **Incompleteness, inconsistency, and accuracy deficits** are the dominant data quality issues in flood datasets — directly applicable to this project's CWC CKAN coverage gap and the Govindpur river-name discrepancy.
2. **Sensor faults** (exemplified by the Anandpur 2021-2025 spike of 944.51 m) are common in telemetry-based records and must be detected and removed before training.
3. Datasets frequently have **temporal coverage bias** (data-sparse during historical high-flood periods) — consistent with this project's finding that all CWC data starts 2014-06-16 regardless of labelled period.
4. Uncertainty in flood event labels propagates into classifier uncertainty; models trained on uncertain labels produce unreliable probability estimates.
5. The review recommends **documenting and quantifying** data quality limitations alongside model outputs — not hiding them in supplementary material.

**Limitations noted in source:**
- Review covers flood prediction broadly (physical models, statistical models, ML) — ML-specific quality recommendations are not separated.
- Mitigation strategies vary widely by input type; no universal protocol.

**Project decision informed:**
- Provides scientific justification for the revised negative label count (1,865 defensible vs. 5,612 originally claimed) — uncertain labels must be separated.
- Confirms that the Govindpur UNRESOLVED classification is correct: inconsistent station metadata should not be accepted without independent resolution.
- Confirms that the Anandpur 2021-2025 sensor spike (944.51 m) must be treated as a data quality error and removed before any model training.
- Supports documentation of all known uncertainties in the review package README — consistent with what was done in Milestone 2C.

---

## Cross-Paper Synthesis for DisasterNet AI

| Project decision | Supporting papers |
|-----------------|-------------------|
| NO-GO for onset classification training (5 positives) | Paper 3 (rare event survey — "extremely rare" regime) |
| Regression (Target C) as the feasible near-term track | Papers 2, 4 (regression dominates the literature at 24+ h) |
| Govindpur UNRESOLVED (river name discrepancy) | Paper 5 (data inconsistency must be documented, not accepted) |
| Anandpur spike removal required | Paper 5 (sensor faults are common; must be cleaned) |
| SMOTE restriction is correct | Paper 3 (synthetic oversampling unreliable with very few genuine examples) |
| Defensible negatives require INDOFLOODS coverage confirmation | Paper 5 (incomplete records propagate label uncertainty) |
| Pre-2014 CWC acquisition path is worth pursuing | Paper 3 (increasing positives from 5→40 would shift from "extremely rare" to "very rare" and open standard methods) |
| Station-held-out and basin-held-out validation for regression | Papers 2, 4 (standard evaluation design for regional flood models) |
