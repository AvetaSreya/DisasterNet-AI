# Milestone 2E — IMD Rainfall Temporal Availability & Leakage Audit

## 1. Observation Window Convention (Verified)

Per **Pai et al. (2014)** (*MAUSAM*, 65(1), 1–18) and India Meteorological Department (IMD) standard practice:
- The daily gridded rainfall value labelled with calendar date $D$ represents the **24-hour accumulated rainfall from `08:30 IST` on $D-1$ to `08:30 IST` on $D$** (`03:00 UTC` $D-1$ to `03:00 UTC` $D$).
- Note that this differs from CWC daily maximum water level (`daily_max_wl_m`), which is aggregated over the civil calendar day `00:00–23:59 IST`.

## 2. Publication Timing & Operational Availability (Unverified / Lagged)

- **Archive Product (`imdlib` default / IMD Pune annual `.grd` and `.nc` files):** Updated **annually** after calendar-year completion and multi-station QC (6,955+ stations in Pai et al., 2014). Individual daily publication timestamps do **not** exist in historical files.
- **Real-Time Provisional Product (`imdlib` `source='realtime'`):** IMD Pune does **not** publish a documented fixed-hour daily release SLA for the $0.25^\circ \times 0.25^\circ$ real-time gridded rainfall product. In practice, station telemetry collection, QC, and grid interpolation introduce delays ranging from **several hours to multiple days** (with `imdlib` documentation noting missing/incomplete recent dates and recommending multi-day buffers).
- **Retrospective Corrections:** Real-time provisional gridded values are subject to revision when IMD Pune compiles the finalized annual archive.
- **Prior Internal Claim Discrepancy:** An earlier Milestone 2B note (`imd_download_validation.md`) stated that IMD publishes previous-day gridded rainfall by `~09:00 IST`; **no official IMD documentation or timestamp log corroborates this claim**, so it cannot be relied upon.

## 3. Feature Availability Matrix (Forecast Issued at End of Day $D$, ~23:59 IST)

| Candidate feature | Observation period (IST) | Expected availability | Safe for forecast at end of D? |
|---|---|---|---|
| **Rainfall D** | `08:30` $D-1$ to `08:30` $D$ | **Unverified** (annual archive only in historical files; real-time gridded delay ranges from hours to days with no official SLA) | **No / Unknown** (unverified operationally; unsafe to assume real-time availability on day $D$) |
| **Rainfall D-1** | `08:30` $D-2$ to `08:30` $D-1$ | **Unverified** (no historical publication timestamps; ~39.5 h elapsed by end of $D$, but real-time gridded lags can exceed 1–2 days) | **Unknown** operationally; **Research approximation only** (conservative 1-day lag) |
| **Rainfall D-2** | `08:30` $D-3$ to `08:30` $D-2$ | **Unverified** (no historical publication timestamps; ~63.5 h elapsed by end of $D$) | **Unknown** operationally; **Yes (research approximation)** |
| **Rainfall D-3** | `08:30` $D-4$ to `08:30` $D-3$ | **Unverified** (no historical publication timestamps; ~87.5 h elapsed by end of $D$) | **Unknown** operationally; **Yes (research approximation)** |
| **Rainfall D-7 cumulative** (`D-1` to `D-7` or `D-2` to `D-7`) | `08:30` $D-8$ to `08:30` $D-1$ (or $D-2$) | **Unverified** (inherits availability of most recent day in window, `D-1` or `D-2`) | **Unknown** operationally; **Yes (research approximation)** if ending at `D-1` or `D-2` |

## 4. Conclusion

1. **Do not use `Rainfall D`** unless same-day gridded publication SLA is independently verified.
2. **Operational vs. Research Distinction:** Because historical daily publication timestamps do not exist and real-time gridded latency is unverified, **no IMD gridded rainfall lag can be certified as operationally safe**. For **offline research**, ending rainfall features at **`D-1`** (or **`D-2`** for stricter latency tolerance) is a defensible research approximation, clearly labelled as such.
