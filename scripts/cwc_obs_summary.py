"""
cwc_obs_summary.py — Detailed per-file analysis of the 10 CWC observation CSVs.
Outputs: milestone_2c_review_package/cwc_observation_summary.csv
"""
import os, csv, sys
import pandas as pd
import numpy as np

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
CWC_DIR  = os.path.join(BASE, "reports", "data_research",
                         "milestone_2c_review_package", "cwc_observations")
OUT_CSV  = os.path.join(BASE, "reports", "data_research",
                         "milestone_2c_review_package", "cwc_observation_summary.csv")

TS_COL   = "Data Acquisition Time"
WL_COL   = "River Water Level Telemetry Hourly (meter)"
TS_FMT   = "%d-%m-%Y %H:%M"

files = sorted(f for f in os.listdir(CWC_DIR) if f.endswith(".csv"))

rows = []
for fn in files:
    path = os.path.join(CWC_DIR, fn)
    print(f"\nProcessing: {fn}")
    try:
        df = pd.read_csv(path, low_memory=False)
    except Exception as e:
        print(f"  ERROR reading: {e}")
        rows.append({"filename": fn, "error": str(e)})
        continue

    n_rows, n_cols = df.shape

    # Station metadata (first row)
    station_name = df["Station"].iloc[0] if "Station" in df.columns else "UNKNOWN"
    river        = df["River"].iloc[0]   if "River"   in df.columns else "UNKNOWN"
    basin        = df["Basin"].iloc[0]   if "Basin"   in df.columns else "UNKNOWN"
    state        = df["State"].iloc[0]   if "State"   in df.columns else "UNKNOWN"

    # Parse timestamps
    if TS_COL not in df.columns:
        print(f"  WARNING: timestamp column not found")
        ts_first = ts_last = unique_dates = unique_ts = dup_ts = None
    else:
        ts = pd.to_datetime(df[TS_COL], format=TS_FMT, errors="coerce")
        valid_ts  = ts.dropna()
        ts_first  = str(valid_ts.min().date()) if len(valid_ts) else "N/A"
        ts_last   = str(valid_ts.max().date()) if len(valid_ts) else "N/A"
        unique_dates  = valid_ts.dt.date.nunique()
        unique_ts     = valid_ts.nunique()
        dup_ts        = int(valid_ts.duplicated().sum())
        nat_count     = int(ts.isna().sum())

        # Sampling pattern: check median gap between consecutive timestamps
        if len(valid_ts) > 1:
            sorted_ts = valid_ts.sort_values()
            diffs = sorted_ts.diff().dropna()
            median_gap_min = diffs.median().total_seconds() / 60
            if median_gap_min < 90:
                sampling = f"hourly (median gap {median_gap_min:.0f} min)"
            else:
                sampling = f"irregular (median gap {median_gap_min:.0f} min)"
        else:
            sampling = "insufficient data"

    # Water level missingness
    if WL_COL in df.columns:
        wl_series = pd.to_numeric(df[WL_COL], errors="coerce")
        missing_wl = int(wl_series.isna().sum())
    else:
        missing_wl = -1

    print(f"  Station: {station_name}  River: {river}  Basin: {basin}")
    print(f"  Rows: {n_rows}  Cols: {n_cols}")
    print(f"  Timestamps: {ts_first} -> {ts_last}")
    print(f"  Unique dates: {unique_dates}  Unique TS: {unique_ts}  Dup TS: {dup_ts}")
    print(f"  Missing WL: {missing_wl}  NaT TS: {nat_count}  Sampling: {sampling}")

    rows.append({
        "filename":          fn,
        "station_name":      station_name,
        "river":             river,
        "basin":             basin,
        "state":             state,
        "file_size_bytes":   os.path.getsize(path),
        "total_rows":        n_rows,
        "total_columns":     n_cols,
        "first_observation": ts_first,
        "last_observation":  ts_last,
        "unique_dates":      unique_dates,
        "unique_timestamps": unique_ts,
        "duplicate_timestamps": dup_ts,
        "nat_timestamps":    nat_count,
        "missing_water_level_count": missing_wl,
        "sampling_pattern":  sampling,
    })

# Write CSV
fieldnames = [
    "filename","station_name","river","basin","state","file_size_bytes",
    "total_rows","total_columns","first_observation","last_observation",
    "unique_dates","unique_timestamps","duplicate_timestamps","nat_timestamps",
    "missing_water_level_count","sampling_pattern"
]
with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)

print(f"\nWritten: {OUT_CSV}  ({len(rows)} rows)")
