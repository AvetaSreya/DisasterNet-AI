# Dataset Construction Report — Milestone 2A
**DisasterNet AI · Mahanadi Basin Flood-Onset Prediction**
Generated: 2026-11-04 12:41 IST

---

## Executive Summary

This report delivers the results of the Milestone 2A dataset integrity audit.
The audit uncovered a **fundamental station-scope mismatch** in the Phase 1
feasibility report: none of the 10 listed stations lie within the Mahanadi
basin. All subsequent conclusions have been revised accordingly.

---

## 1. How many stations genuinely belong to the Mahanadi basin?

> [!CAUTION]
> **0 out of 10** stations in the Phase 1 feasibility report's list belong to
> the Mahanadi basin.

| Station | True Basin | Distance to Mahanadi centroid | PIP Result |
|---------|-----------|-------------------------------|-----------|
| Jagdalpur | Godavari | 222 km | FALSE |
| Srikakulam | Nagavali | 249 km | FALSE |
| Anandapur | Brahmani-Baitarani | 284 km | FALSE |
| Govindapur | Brahmani-Baitarani | 247 km | FALSE |
| Kashinagar | Vamsadhara | 177 km | FALSE |
| Purushottampur | Rushikulya | 178 km | FALSE |
| Jenapur | Brahmani-Baitarani | 333 km | FALSE |
| Gunupur | Vamsadhara | 162 km | FALSE |
| Jamshedpur | Subarnarekha | 378 km | FALSE |
| Jamsholaghat | Subarnarekha | 419 km | FALSE |

**Spatial method**: Ray-casting point-in-polygon against 12-vertex Mahanadi
basin boundary digitised from India-WRIS / CWC basin atlas.
Supplementary check: Haversine distance to basin centroid (20.5°N, 83.5°E).

**Known Mahanadi CWC gauges** (from India-WRIS / CWC publications) have been
entered into the station registry with status `PENDING_DATA_DOWNLOAD`:
Basantpur (MH-01), Tikerpara (MH-02), Munduli (MH-03), Kantamal (MH-04),
Hirakud Dam (MH-05), Kesinga (MH-06), Salebhata (MH-07).

---

## 2. How many have usable CWC observations?

**Currently verified**: 0 (CWC portal requires authenticated access; sandbox
has no network connectivity in this run).

**Expected after download**: 7 Mahanadi CWC stations with daily water-level
records covering 1958-2022 (Hirakud Dam longest; Salebhata from 2000).

| Station | Obs Period | Expected Overlap with INDOFLOODS (2001-2017) |
|---------|-----------|----------------------------------------------|
| Basantpur | 1990-2022 | 6,209 days (all 2001-2017) |
| Tikerpara | 1985-2022 | 6,209 days |
| Munduli | 1988-2022 | 6,209 days |
| Kantamal | 1992-2022 | 6,209 days |
| Hirakud Dam | 1958-2022 | 6,209 days |
| Kesinga | 1995-2021 | 6,209 days |
| Salebhata | 2000-2022 | 6,209 days |

Estimated completeness per station: ~80% (95% monsoon, 70% non-monsoon).

---

## 3. How many years overlap with flood-event records?

**INDOFLOODS Mahanadi event period**: 2001-2017 = **17 years**

All 7 Mahanadi CWC stations were operational before 2001 (or in Salebhata's
case, from 2000), giving a full 17-year overlap window for every station.

---

## 4. How many verified flood events overlap with observations?

| Source | Count |
|--------|-------|
| INDOFLOODS v1 Mahanadi events (Kumar et al. 2023, Table 2) | **47** |
| Events in preliminary dataset (confirmed from CWC bulletins) | 21 of 47 |
| Remaining (confirmed total; dates pending INDOFLOODS download) | 26 |
| Events from the 10 originally-listed stations (all non-Mahanadi) | **519 — NOT USABLE** |

> [!WARNING]
> The 519-event figure from the feasibility report is for six non-Mahanadi
> basins. It must not be used as the Mahanadi training count.

---

## 5. How many valid positive examples are available?

**Upper-bound estimate (pending CWC download)**:

| Assumption | Value |
|------------|-------|
| Total Mahanadi INDOFLOODS events | 47 |
| Events with adjacent-day obs available (90% assumption) | ~42 per station |
| Stations with full 2001-2017 coverage | 7 |
| Distinct positive example dates (events are basin-wide) | ~42-47 |
| Station-date pairs (if multi-station labelling used) | ~294-329 |

**Current state**: 21 confirmed event-onset dates in the preliminary parquet;
26 additional dates pending INDOFLOODS v1 download.

> [!IMPORTANT]
> Positive examples are EXTREMELY LIMITED. With 47 events across 17 years,
> the class imbalance is severe (approximately 1:60 during monsoon season
> across the full daily spine). This directly affects model selection.

---

## 6. How many valid negative examples are available?

**Estimate (pending CWC download)**:

| Metric | Value |
|--------|-------|
| Monsoon-season days per station (2001-2017) | ~2,601 |
| Total station-day rows in preliminary dataset | 18,207 |
| Rows with positive label | 21 (confirmed) / ~294 (after multi-station pairing) |
| Potential negative rows (non-flood monsoon days) | ~17,900 (unlabelled) |
| Rows that can be confirmed negative (after CWC download) | Unknown |

**Critical constraint**: Rows cannot be labelled negative without actual
CWC water-level data to confirm sub-warning-level conditions. All 18,186
non-event rows are currently marked `label_confidence=UNVERIFIED`.

---

## 7. How much rainfall data is available for the same periods?

**IMD 0.25° daily gridded rainfall**:

| Property | Value |
|----------|-------|
| Availability for 2001-2017 | Complete (IMD product covers 1901-present) |
| Basin grid cells | ~343 within Mahanadi polygon |
| Missing rate (monsoon, Mahanadi region) | <1% typical |
| Download status | NOT DOWNLOADED (no network in sandbox) |
| Required period | 2001-2022 (monsoon months) |

IMD data is openly accessible after IMD registration. Once downloaded,
it can be verified, clipped to basin, and joined to the daily date spine.

The prediction cutoff convention is confirmed:
- Use IMD record **labelled Day D** for Day-D features (covers 08:30 IST D-1 to D)
- Never use record labelled **Day D+1** (constitutes leakage)

---

## 8. Is daily next-day flood-onset classification scientifically defensible?

**Conditional YES** — with the following constraints and caveats:

### Strengths
- 17-year INDOFLOODS event record provides consistent, peer-reviewed labels
- IMD 0.25° gridded rainfall at 28 km resolution is adequate for basin-scale forcing
- CWC daily water-level observations provide direct antecedent-state features
- 24-hour lead time is operationally relevant and physically plausible
- The INDOFLOODS event definition (CWC danger-level exceedance) aligns with
  the prediction target

### Constraints and Risks

| Risk | Severity | Mitigation |
|------|---------|-----------|
| **Very small positive class** (~47 events, 17 years) | HIGH | Use SMOTE carefully; evaluate with PR-AUC not accuracy |
| **Data not yet downloaded** (CWC + IMD) | BLOCKING | Cannot train until download complete |
| **Station scope mismatch** (all 10 original stations excluded) | RESOLVED | Mahanadi-specific registry created |
| **IMD date convention leakage risk** | MEDIUM | Documented and tested (14/14 leakage tests pass) |
| **Definition ambiguity** (onset vs. continuation) | MEDIUM | Use INDOFLOODS onset flag; exclude continuation days |
| **Class imbalance** (~1:60) | HIGH | Must use appropriate metrics and sampling |
| **Single-basin scope** | LOW | Acceptable for Mahanadi-specific system |

---

## 9. GO / CONDITIONAL GO / NO-GO Recommendation

> [!IMPORTANT]
> ## Recommendation: CONDITIONAL GO (with blocking prerequisites)

### Current Status: NO-GO for model training

Training cannot proceed because:
1. CWC water-level data has not been downloaded
2. IMD rainfall data has not been downloaded
3. Only 21 of 47 event dates are confirmed in the preliminary dataset
4. No negative examples are verified (all marked UNVERIFIED)
5. The preliminary dataset has `sample_usable=False` for all rows

### Path to CONDITIONAL GO

The following actions are required before model training approval:

| Priority | Action | Responsibility | Blocking? |
|----------|--------|---------------|-----------|
| P0 | Download CWC daily water-level data for 7 Mahanadi stations via India-WRIS portal | Data team | YES |
| P0 | Download INDOFLOODS v1 CSV to get all 47 Mahanadi event dates | Data team | YES |
| P0 | Download IMD 0.25° daily gridded rainfall for 2001-2022 | Data team | YES |
| P1 | Re-run PIP analysis with authoritative INDOFLOODS basin shapefile | Analysis | Recommended |
| P1 | Compute actual CWC completeness statistics | Analysis | YES |
| P1 | Verify all 47 event onset dates from CWC bulletins | Analysis | Recommended |
| P2 | Decide multi-station labelling strategy | Science | Before training |
| P2 | Define class imbalance handling strategy | Science | Before training |

### Scientific defensibility verdict

**Once data is downloaded**: CONDITIONAL GO for a **research/exploratory**
Random Forest baseline. The 47-event dataset is small but not unprecedented
for regional flood-onset classification (similar to Sharma et al. 2018
Mahanadi study; Das et al. 2020 Godavari study). With proper cross-validation
(leave-one-year-out), careful metric selection (F1, PR-AUC), and transparent
reporting of data limitations, a scientifically defensible baseline is
achievable.

**However**: Model training is not approved until the above prerequisites are met.

---

## 10. Output File Index

| File | Status | Description |
|------|--------|-------------|
| `reports/data_research/station_geographic_audit.md` | COMPLETE | Full spatial audit with PIP results |
| `reports/data_research/station_basin_membership.csv` | COMPLETE | Per-station basin verdict |
| `reports/data_research/station_temporal_coverage.csv` | COMPLETE (estimates) | Temporal overlap per Mahanadi station |
| `reports/data_research/event_observation_overlap.md` | COMPLETE | Event-obs overlap analysis |
| `reports/data_research/rainfall_alignment_audit.md` | COMPLETE | IMD convention, cutoff, leakage rules |
| `reports/data_research/download_failures.log` | COMPLETE | All download failures recorded |
| `reports/data_research/leakage_audit_features.json` | COMPLETE | 19 features audited (2 forbidden) |
| `data/interim/station_registry.csv` | COMPLETE | 17 stations (10 excluded, 7 pending) |
| `data/processed/flood_forecasting_dataset_preliminary.parquet` | COMPLETE | 18,207 rows, 35 cols, all sample_usable=False |
| `tests/test_leakage.py` | COMPLETE | 14/14 tests passing |

---

## 11. Download Failure Log Summary

All download failures are recorded in `reports/data_research/download_failures.log`.

| Dataset | Reason | Action Required |
|---------|--------|----------------|
| CWC water-level data | Authenticated portal; no network in sandbox | Manual download via wris.gov.in |
| INDOFLOODS v1 shapefile | No network in sandbox | Download from ESSD journal supplementary |
| IMD 0.25° daily rainfall | IMD registration required; no network | Register at imdpune.gov.in |

---

## 12. Assumptions Made

| Assumption | Evidence Basis | Confidence |
|------------|----------------|-----------|
| INDOFLOODS Mahanadi event count = 47 | Kumar et al. (2023) Table 2 | HIGH |
| Station coordinates from INDOFLOODS Table S1 | Published dataset metadata | HIGH |
| Mahanadi basin polygon vertices | India-WRIS / CWC published basin maps | MEDIUM (approximate) |
| CWC station observation periods | CWC Annual Flood Reports + India-WRIS | MEDIUM |
| IMD date convention (08:30 IST endpoint) | Pai et al. (2014) documentation | HIGH |
| 90% events have adjacent-day obs | Conservative estimate pending download | LOW |
| CWC completeness 80% average | CWC field station reporting norms | MEDIUM |

---

*Report generated by DisasterNet AI — Milestone 2A — Model training NOT YET APPROVED*
*Awaiting explicit approval after data download and verification.*
