# Milestone 2F — Controlled IMD Rainfall Acquisition Report

## 1. Objective & Scope

Acquire and verify the 7 missing annual IMD $0.25^\circ \times 0.25^\circ$ daily gridded rainfall files (`2014`, `2019`, `2021`, `2022`, `2023`, `2024`, `2025`) required for full overlap with [`milestone_2d_1_regression_pairs.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/data/processed/milestone_2d_1_regression_pairs.csv), while leaving the existing `2020.grd` file untouched.

## 2. Official Source & Acquisition Protocol

- **Official Source:** IMD Pune Gridded Daily Rainfall (`https://imdpune.gov.in/cmpg/Griddata/rainfall.php`) accessed via `imdlib` v0.4.0 (`imdlib.get_data("rain", year, year, fn_format="yearwise")`).
- **Format & Encoding:** IMD annual binary `.grd` (little-endian IEEE-754 float32), `0.25° × 0.25°` (`6.5°N–38.5°N`, `66.5°E–100.0°E`, `129 × 135` grid), units `mm/day`, missing value `-999.0`.
- **Controlled Staging:** Each year was downloaded to a temporary staging folder (`data/raw/imd/_tmp_download/`), verified for non-zero size and `xarray` readability via `imdlib.open_data`, and then moved atomically into `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\`.

## 3. Acquisition Inventory Summary

| Year | Status | Path | Size (bytes) | Days | Valid Min / Mean / Max (mm/day) |
|---:|---|---|---:|---:|---|
| **2014** | `ACQUIRED_VERIFIED` | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2014.grd` | 25,425,900 | 365 | 0.000 / 3.095 / 711.065 |
| **2019** | `ACQUIRED_VERIFIED` | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2019.grd` | 25,425,900 | 365 | 0.000 / 3.553 / 487.105 |
| **2020** | `EXISTING_UNMODIFIED` | `D:\DisasterNet-AI\data\raw\imd\rain\2020.grd` | 25,495,560 | 366 | 0.000 / 3.488 / 539.913 |
| **2021** | `ACQUIRED_VERIFIED` | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2021.grd` | 25,425,900 | 365 | 0.000 / 3.449 / 526.711 |
| **2022** | `ACQUIRED_VERIFIED` | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2022.grd` | 25,425,900 | 365 | 0.000 / 3.493 / 979.145 |
| **2023** | `ACQUIRED_VERIFIED` | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2023.grd` | 25,425,900 | 365 | 0.000 / 3.249 / 689.037 |
| **2024** | `ACQUIRED_VERIFIED` | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2024.grd` | 25,495,560 | 366 | 0.000 / 3.555 / 660.549 |
| **2025** | `ACQUIRED_VERIFIED` | `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\rain\2025.grd` | 25,425,900 | 365 | 0.000 / 3.635 / 469.210 |

Full metadata and checksums are recorded in [`milestone_2f_imd_acquisition_inventory.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/data_research/milestone_2f_imd_acquisition_inventory.csv) and [`milestone_2f_imd_checksum_manifest.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/data_research/milestone_2f_imd_checksum_manifest.csv).

## 4. Coverage Recalculation Summary

Using unmodified `milestone_2d_1_regression_pairs.csv` (`2,991` total pairs; `2,857` primary; `134` limited), verified in [`milestone_2f_rainfall_coverage_reassessment.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/data_research/milestone_2f_rainfall_coverage_reassessment.csv):

- **Existing 2020-only:** `813 / 2,857` primary pairs (`28.46%`) and `813 / 2,991` total pairs (`27.18%`) have complete `D-1..D-7` windows; `0 / 134` limited-station pairs covered.
- **All Acquired Years (`2014, 2019–2025`):** **`2,857 / 2,857` primary pairs (`100.00%`)**, **`134 / 134` limited pairs (`100.00%`)**, **`1,328 / 1,328` Anandpur exploratory pairs (`100.00%`)**, and **`2,991 / 2,991` total pairs (`100.00%`)** have complete `D-1`, `D-1..D-3`, and `D-1..D-7` valid rainfall windows.
