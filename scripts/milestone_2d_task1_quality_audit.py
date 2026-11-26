"""
milestone_2d_task1_quality_audit.py
Full CWC observation quality audit for all 10 station files.
Outputs: milestone_2d_cwc_quality_audit.csv + JSON data for report writer.
"""
import os, csv, json
import pandas as pd
import numpy as np
from datetime import timedelta

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
CWC_DIR  = os.path.join(BASE, "data", "raw", "cwc")
OUT_CSV  = os.path.join(BASE, "reports", "data_research", "milestone_2d_cwc_quality_audit.csv")
OUT_JSON = os.path.join(BASE, "reports", "data_research", "milestone_2d_quality_data.json")

TS_COL = "Data Acquisition Time"
WL_COL = "River Water Level Telemetry Hourly (meter)"
TS_FMT = "%d-%m-%Y %H:%M"

METADATA_CSV = os.path.join(BASE, "data", "raw", "indofloods", "metadata_indofloods.csv")
meta = pd.read_csv(METADATA_CSV)
meta["gauge_num"] = meta["GaugeID"].str.extract(r"INDOFLOODS-gauge-(\d+)").astype(int)

# Station identity from Task B audit
STATION_META = {
    "cwc_wl_adityapur_subarnarekha_1991_2020.csv":        (None,  "REJECTED",   "Different station from gauge-308; 5120m away"),
    "cwc_wl_adityapur_subarnarekha_2021_2025.csv":        (None,  "REJECTED",   "Different station from gauge-308; 5120m away"),
    "cwc_wl_akhuapada_1991_2020.csv":                     (694,   "PROBABLE",   "Baitarani; name match; obs window before INDOFLOODS start"),
    "cwc_wl_anandpur_baitarani_1991_2020.csv":            (739,   "PROBABLE",   "Anandapur; 5m coord; Baitarani"),
    "cwc_wl_anandpur_baitarani_2021_2025.csv":            (739,   "PROBABLE",   "Same physical station as above; 2021-2025 period"),
    "cwc_wl_govindpur_burhabalang_1991_2020.csv":         (707,   "UNRESOLVED", "CWC:Burhabalang vs INDOFLOODS:Subernarekha; 319m coord"),
    "cwc_wl_jamshedpur_subarnarekha_1991_2020.csv":       (308,   "CONFIRMED",  "Jamshedpur; 5m coord; Subarnarekha"),
    "cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv":     (727,   "CONFIRMED",  "Jamsholaghat; 4m coord; Subarnarekha"),
    "cwc_wl_jenapur_1991_2020.csv":                       (759,   "PROBABLE",   "Jenapur; 1202m coord; Brahmani; same name+basin"),
    "cwc_wl_rajghat_subarnarekha_1991_2020.csv":          (731,   "CONFIRMED",  "Rajghat; 5m coord; Subarnarekha"),
}

rows = []
json_data = {}

for fn in sorted(STATION_META.keys()):
    gauge_num, match_cat, match_note = STATION_META[fn]
    path = os.path.join(CWC_DIR, fn)
    print(f"\n{'='*70}\n{fn}")

    df = pd.read_csv(path, low_memory=False)
    n_total_rows = len(df)

    # Station metadata from first row
    station = df["Station"].iloc[0]  if "Station"   in df else "?"
    river   = df["River"].iloc[0]    if "River"     in df else "?"
    basin   = df["Basin"].iloc[0]    if "Basin"     in df else "?"
    state   = df["State"].iloc[0]    if "State"     in df else "?"
    cwc_lat = df["Latitude"].iloc[0] if "Latitude"  in df else None
    cwc_lon = df["Longitude"].iloc[0]if "Longitude" in df else None

    # --- Timestamps ---
    ts_raw = df[TS_COL]
    ts = pd.to_datetime(ts_raw, format=TS_FMT, errors="coerce")
    n_valid_ts  = int(ts.notna().sum())
    n_nat_ts    = int(ts.isna().sum())

    # Duplicate timestamps
    n_dup_ts = int(ts.duplicated().sum())

    ts_sorted = ts.dropna().sort_values().reset_index(drop=True)
    if len(ts_sorted) == 0:
        print("  NO VALID TIMESTAMPS"); continue

    obs_start = ts_sorted.iloc[0]
    obs_end   = ts_sorted.iloc[-1]
    span_days = (obs_end - obs_start).days + 1

    # Unique observation dates
    obs_dates = pd.Series(ts.dropna().dt.date.unique())
    n_unique_dates = len(obs_dates)
    pct_day_coverage = round(100 * n_unique_dates / span_days, 1)

    # Intervals between consecutive timestamps
    diffs = ts_sorted.diff().dropna()
    diffs_min = diffs.dt.total_seconds() / 60
    median_interval_min = float(diffs_min.median())
    min_interval_min    = float(diffs_min.min())
    max_interval_min    = float(diffs_min.max())
    pct_hourly = round(100 * (diffs_min.between(50, 70)).mean(), 1)  # within 50-70 min of hourly

    # Long gaps (> 2 hours = 120 min)
    long_gaps = diffs_min[diffs_min > 120]
    n_long_gaps = len(long_gaps)
    max_gap_hrs = round(float(long_gaps.max()) / 60, 1) if n_long_gaps > 0 else 0
    # Gaps > 1 day
    day_gaps = diffs_min[diffs_min > 1440]
    n_day_gaps = len(day_gaps)

    # Observations per day
    obs_per_day = ts.dropna().dt.date.value_counts()
    median_obs_per_day = float(obs_per_day.median())
    min_obs_per_day    = int(obs_per_day.min())
    max_obs_per_day    = int(obs_per_day.max())
    pct_days_ge20 = round(100 * (obs_per_day >= 20).mean(), 1)
    pct_days_ge12 = round(100 * (obs_per_day >= 12).mean(), 1)
    pct_days_lt6  = round(100 * (obs_per_day < 6).mean(),  1)

    # --- Water level ---
    wl_raw = df[WL_COL]
    wl = pd.to_numeric(wl_raw, errors="coerce")
    n_valid_wl   = int(wl.notna().sum())
    n_missing_wl = int(wl.isna().sum())
    n_nonnumeric = int((wl_raw.notna() & wl.isna()).sum())  # was present but not parseable

    wl_min  = float(wl.min())  if n_valid_wl > 0 else None
    wl_max  = float(wl.max())  if n_valid_wl > 0 else None
    wl_mean = float(wl.mean()) if n_valid_wl > 0 else None
    wl_std  = float(wl.std())  if n_valid_wl > 0 else None
    wl_p99  = float(wl.quantile(0.99)) if n_valid_wl > 0 else None
    wl_p01  = float(wl.quantile(0.01)) if n_valid_wl > 0 else None

    # Spikes: values > mean + 10*std or < 0
    if wl_std and wl_std > 0:
        spike_high = (wl > (wl_mean + 10 * wl_std)).sum()
        spike_neg  = (wl < 0).sum()
    else:
        spike_high = spike_neg = 0

    # Sudden changes: consecutive WL difference > 5 m (within-hour)
    df["_ts"] = ts
    df["_wl"] = wl
    df_valid = df.dropna(subset=["_ts", "_wl"]).sort_values("_ts")
    consec_diff = df_valid["_wl"].diff().abs()
    n_large_step = int((consec_diff > 5).sum())

    # INDOFLOODS metadata for this gauge
    indo_warn = indo_danger = indo_lat = indo_lon = None
    if gauge_num:
        m = meta[meta["gauge_num"] == gauge_num]
        if len(m):
            indo_warn   = m.iloc[0].get("Warning Level", None)
            indo_danger = m.iloc[0].get("Danger Level", None)
            indo_lat    = m.iloc[0]["Latitude"]
            indo_lon    = m.iloc[0]["Longitude"]

    coord_diff_m = None
    if all(x is not None for x in [cwc_lat, cwc_lon, indo_lat, indo_lon]):
        import math
        d_lat = abs(float(cwc_lat) - float(indo_lat))
        d_lon = abs(float(cwc_lon) - float(indo_lon))
        coord_diff_m = round(((d_lat*111000)**2 + (d_lon*95000)**2)**0.5, 0)

    print(f"  Station:{station} River:{river} Basin:{basin} Match:{match_cat}")
    print(f"  Rows:{n_total_rows} ValidTS:{n_valid_ts} NaT:{n_nat_ts} DupTS:{n_dup_ts}")
    print(f"  Window:{obs_start.date()}→{obs_end.date()} ({span_days} cal days) UniqDates:{n_unique_dates} ({pct_day_coverage}%)")
    print(f"  Intervals(min): median={median_interval_min:.0f} min={min_interval_min:.0f} max={max_interval_min:.0f} pct_hourly={pct_hourly}%")
    print(f"  LongGaps(>2h):{n_long_gaps} max={max_gap_hrs}h DayGaps:{n_day_gaps}")
    print(f"  Obs/day: median={median_obs_per_day} min={min_obs_per_day} max={max_obs_per_day} pct>=20:{pct_days_ge20}% pct<6:{pct_days_lt6}%")
    print(f"  WL: min={wl_min} max={wl_max} mean={round(wl_mean,2) if wl_mean else None} std={round(wl_std,2) if wl_std else None}")
    print(f"  WL: MissingWL:{n_missing_wl} NonNumeric:{n_nonnumeric} Spikes(>mean+10sd):{spike_high} Neg:{spike_neg} LargeSteps:{n_large_step}")
    print(f"  Thresholds: Warning={indo_warn} Danger={indo_danger} CoordDiff:{coord_diff_m}m")

    row = {
        "filename": fn,
        "station_name": station,
        "gauge_num": gauge_num if gauge_num else "",
        "river": river,
        "basin": basin,
        "state": state,
        "cwc_lat": cwc_lat,
        "cwc_lon": cwc_lon,
        "indo_lat": indo_lat,
        "indo_lon": indo_lon,
        "coord_diff_m": coord_diff_m if coord_diff_m else "",
        "match_category": match_cat,
        "match_note": match_note,
        "total_rows": n_total_rows,
        "valid_timestamps": n_valid_ts,
        "nat_timestamps": n_nat_ts,
        "duplicate_timestamps": n_dup_ts,
        "obs_start": str(obs_start.date()),
        "obs_end":   str(obs_end.date()),
        "span_days": span_days,
        "unique_obs_dates": n_unique_dates,
        "pct_day_coverage": pct_day_coverage,
        "median_interval_min": round(median_interval_min,1),
        "min_interval_min":    round(min_interval_min,1),
        "max_interval_hr":     max_gap_hrs,
        "pct_intervals_hourly": pct_hourly,
        "n_long_gaps_gt2h": n_long_gaps,
        "n_day_gaps": n_day_gaps,
        "median_obs_per_day": median_obs_per_day,
        "min_obs_per_day": min_obs_per_day,
        "max_obs_per_day": max_obs_per_day,
        "pct_days_ge20_obs": pct_days_ge20,
        "pct_days_ge12_obs": pct_days_ge12,
        "pct_days_lt6_obs": pct_days_lt6,
        "valid_wl_readings": n_valid_wl,
        "missing_wl_readings": n_missing_wl,
        "nonnumeric_wl": n_nonnumeric,
        "wl_min_m": round(wl_min,3) if wl_min is not None else "",
        "wl_max_m": round(wl_max,3) if wl_max is not None else "",
        "wl_mean_m": round(wl_mean,3) if wl_mean is not None else "",
        "wl_std_m":  round(wl_std,3)  if wl_std  is not None else "",
        "wl_p01_m":  round(wl_p01,3)  if wl_p01  is not None else "",
        "wl_p99_m":  round(wl_p99,3)  if wl_p99  is not None else "",
        "spike_high_count": int(spike_high),
        "negative_wl_count": int(spike_neg),
        "large_consec_step_count": n_large_step,
        "warning_level_m": indo_warn if indo_warn else "",
        "danger_level_m":  indo_danger if indo_danger else "",
    }
    rows.append(row)
    json_data[fn] = {k: (v if not isinstance(v, (np.integer, np.floating)) else float(v)) for k,v in row.items()}

fieldnames = list(rows[0].keys())
with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)

with open(OUT_JSON, "w", encoding="utf-8") as f:
    json.dump(json_data, f, indent=2, default=str)

print(f"\nWritten: {OUT_CSV}  ({len(rows)} rows)")
print(f"Written: {OUT_JSON}")
