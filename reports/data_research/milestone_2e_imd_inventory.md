# Milestone 2E — IMD Rainfall File Inventory

## 1. Search Scope

Searched both project workspaces (`C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\` and `D:\DisasterNet-AI\`) for `.grd`, `.nc`, `.nc4`, `.csv`, `.parquet`, `.zip`, metadata, and download scripts/logs.

## 2. Located IMD Rainfall Data Files

Only **one** IMD rainfall data file exists across both workspaces:

| Property | Verified Value |
|---|---|
| **Exact Path** | `D:\DisasterNet-AI\data\raw\imd\rain\2020.grd` |
| **Primary Workspace Copy** | None (`C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\imd\` does not exist) |
| **Format** | IMD annual binary grid (`.grd`, little-endian IEEE-754 float32 with Fortran record overhead) |
| **File Size** | 25,495,560 bytes (24.31 MB) |
| **SHA-256 (first 16 hex)** | `e19532760221e687` |
| **Years & Dates Covered** | `2020-01-01` to `2020-12-31` (366 days, leap year) |
| **Spatial Resolution** | `0.25° × 0.25°` (WGS-84 / EPSG:4326) |
| **Latitude Coverage** | `6.5°N` to `38.5°N` (129 grid points) |
| **Longitude Coverage** | `66.5°E` to `100.0°E` (135 grid points) |
| **Units** | `mm/day` |
| **Missing-Value Encoding** | `-999.0` in raw binary (`NaN` when opened via `imdlib.open_data(...).get_xarray()`); 71.50% of bounding-box cells are ocean/non-India |
| **Time Convention** | Daily 24-hour accumulation ending at `08:30 IST` on the labelled date (verified via Pai et al., 2014 / IMD documentation; see Task B) |
| **Complete & Readable** | **Yes** — verified via `imdlib 0.4.0` + `xarray 2026.9.0` (shape `(366, 129, 135)`, valid min `0.000`, mean `3.488`, max `539.913` mm/day) |
| **CWC Regression Overlap** | **Yes (2020 only)** — covers all `280` unique `date_D` dates in 2020 (`839` of `2,991` total regression pairs) |

Detailed machine-readable metrics are saved in [`milestone_2e_imd_coverage.csv`](file:///C:/Users/HP/.gemini/antigravity/scratch/DisasterNet/reports/data_research/milestone_2e_imd_coverage.csv).

## 3. Related Scripts and Prior Documentation Found

- `D:\DisasterNet-AI\scripts\data_research\inspect_imd.py` — download/inspection script (HTTP POST to `RF25.php` / `imdlib`).
- `D:\DisasterNet-AI\scripts\data_research\quick_imd_inspect.py` — quick inspection script.
- `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\src\03_rainfall_alignment.py` — Milestone 2A alignment script.
- `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\reports\data_research\imd_download_validation.md` — Milestone 2B validation report.
- `C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\reports\data_research\rainfall_alignment_audit.md` — Milestone 2A alignment report.
- `D:\DisasterNet-AI\reports\data_research\imd_investigation.md` — earlier IMD investigation notes.

No `.nc` or `.nc4` IMD files are present on disk; all other years (`2014`, `2019`, `2021–2025`) required for full CWC overlap have **not** been downloaded.
