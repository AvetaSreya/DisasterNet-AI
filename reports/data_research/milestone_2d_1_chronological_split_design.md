# Milestone 2D.1 — Chronological Split Design and Embargo Specification

## 1. Proposed Chronological Split

- **Train:** 2014–2018 (calendar years, inclusive)
- **Validation:** 2019
- **Test:** 2020
- **Held-Out / Extended (Anandpur only):** 2021–2025

Random train/test splitting is strictly prohibited to prevent temporal autocorrelation leakage.

## 2. Actual Data Coverage by Station and Split

| Station | Role | Split Period | $N$ Pairs | Date Range | Monsoon Pairs | High-Water Pairs ($WL_D > \text{Warn}$) | High-Water Targets ($WL_{D+1} > \text{Warn}$) |
|---|---|---|---:|---|---:|---:|---:|
| **Anandpur** | Primary | Train (2014–2018) | 61 | `2014-06-16` to `2014-09-04` | 61 | 3 | 1 |
| **Anandpur** | Primary | Validation (2019) | 244 | `2019-02-01` to `2019-12-31` | 73 | 2 | 1 |
| **Anandpur** | Primary | Test (2020) | 260 | `2020-01-01` to `2020-12-06` | 86 | 5 | 4 |
| **Anandpur** | Primary | Extended (2021–2025) | 763 | `2021-01-01` to `2025-05-23` | 159 | 4 | 3 |
| **Jamsholaghat** | Primary | Train (2014–2018) | 69 | `2014-06-17` to `2014-09-04` | 69 | 0 | 0 |
| **Jamsholaghat** | Primary | Validation (2019) | 247 | `2019-02-01` to `2019-12-31` | 73 | 3 | 3 |
| **Jamsholaghat** | Primary | Test (2020) | 50 | `2020-01-01` to `2020-03-16` | 0 | 1 | 1 |
| **Jenapur** | Primary | Train (2014–2018) | 68 | `2014-06-16` to `2014-09-04` | 68 | 0 | 0 |
| **Jenapur** | Primary | Validation (2019) | 246 | `2019-02-01` to `2019-12-31` | 73 | 0 | 0 |
| **Jenapur** | Primary | Test (2020) | 252 | `2020-01-01` to `2020-12-06` | 77 | 4 | 4 |
| **Jamshedpur** | Primary | Train (2014–2018) | 70 | `2014-06-16` to `2014-09-04` | 70 | 0 | 0 |
| **Jamshedpur** | Primary | Validation (2019) | 250 | `2019-02-01` to `2019-12-31` | 73 | 0 | 0 |
| **Jamshedpur** | Primary | Test (2020) | 277 | `2020-01-01` to `2020-12-06` | 92 | 0 | 0 |
| **Akhuapada** | Limited | Train (2014–2018) | 70 | `2014-06-16` to `2014-09-04` | 70 | 9 | 8 |
| **Rajghat** | Limited | Train (2014–2018) | 64 | `2014-06-20` to `2014-09-04` | 64 | 4 | 3 |

## 3. Critical Limitation: Single-Season Training Window (2014–2018)

Because all stations share a systemwide CWC CKAN gap from **September 2014 to January 2019 (~1,588 days)**, the `Train (2014–2018)` split contains **only a single 80-day monsoon window in 2014**:
- Only **268 primary-station training pairs** exist (61–70 per station) vs **987** in Validation (2019) and **839** in Test (2020).
- **Zero** high-water training pairs exist for Jamsholaghat, Jenapur, and Jamshedpur; only **3** exist for Anandpur.
- For **Anandpur**, an alternative single-station expanding-window design (e.g., Train 2014–2021, Val 2022–2023, Test 2024–2025) would provide far more multi-year training coverage once IMD rainfall features are joined.

## 4. Boundary Embargo Rule

At split boundaries (`2018-12-31 / 2019-01-01`, `2019-12-31 / 2020-01-01`, and `2020-12-31 / 2021-01-01`):
- **Rule:** Exclude the **first 3 pairs** in the new split period (or mask `D_minus1_max_wl`, `D_minus2_max_wl`, `D_minus3_max_wl`, and their changes to `NaN` for those boundary days) so no lag feature crosses a split boundary.
- Note: Between 2014 and 2019, the ~1,588-day gap already isolates 2019 from 2014. Between 2019 and 2020, all 4 primary stations have continuous records across `2019-12-31 -> 2020-01-01` (4 boundary pairs affected per lag window). Between 2020 and 2021 at Anandpur, `2020-12-31 -> 2021-01-01` is contiguous, so the embargo applies at `2021-01-01` if 2021+ is used as a separate split.
