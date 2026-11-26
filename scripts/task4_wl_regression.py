"""
task4_wl_regression.py
Water-level regression feasibility: per verified CWC station,
compute daily coverage, missingness, gap analysis, and
valid next-day input-target pairs.
Outputs: water_level_regression_feasibility.csv
"""
import os, csv
import pandas as pd
import numpy as np
from datetime import timedelta

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
CWC_DIR  = os.path.join(BASE, "data", "raw", "cwc")
OUT_CSV  = os.path.join(BASE, "reports", "data_research", "water_level_regression_feasibility.csv")

TS_COL = "Data Acquisition Time"
WL_COL = "River Water Level Telemetry Hourly (meter)"
TS_FMT = "%d-%m-%Y %H:%M"

# Verified stations (CONFIRMED + PROBABLE) — exclude REJECTED (Adityapur) and UNRESOLVED (Govindpur)
STATION_FILES = {
    "Anandpur (1991-2020)":     "cwc_wl_anandpur_baitarani_1991_2020.csv",
    "Anandpur (2021-2025)":     "cwc_wl_anandpur_baitarani_2021_2025.csv",
    "Jamsholaghat":             "cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv",
    "Jenapur":                  "cwc_wl_jenapur_1991_2020.csv",
    "Jamshedpur":               "cwc_wl_jamshedpur_subarnarekha_1991_2020.csv",
    "Akhuapada":                "cwc_wl_akhuapada_1991_2020.csv",
    "Rajghat":                  "cwc_wl_rajghat_subarnarekha_1991_2020.csv",
}

# Warning/danger levels from INDOFLOODS metadata (Warning Level, Danger Level columns)
# We'll read these from metadata
METADATA_CSV = os.path.join(BASE, "data", "raw", "indofloods", "metadata_indofloods.csv")
meta = pd.read_csv(METADATA_CSV)
meta["gauge_num"] = meta["GaugeID"].str.extract(r"INDOFLOODS-gauge-(\d+)").astype(int)

GAUGE_MAP = {
    "Anandpur (1991-2020)":  739,
    "Anandpur (2021-2025)":  739,
    "Jamsholaghat":          727,
    "Jenapur":               759,
    "Jamshedpur":            308,
    "Akhuapada":             694,
    "Rajghat":               731,
}

rows = []

for label, fn in STATION_FILES.items():
    path = os.path.join(CWC_DIR, fn)
    df = pd.read_csv(path, low_memory=False)

    station_name = df["Station"].iloc[0]
    river        = df["River"].iloc[0]
    basin        = df["Basin"].iloc[0]
    cwc_lat      = df["Latitude"].iloc[0]
    cwc_lon      = df["Longitude"].iloc[0]

    ts = pd.to_datetime(df[TS_COL], format=TS_FMT, errors="coerce")
    wl = pd.to_numeric(df[WL_COL], errors="coerce")
    df["_ts"] = ts
    df["_wl"] = wl
    df["_date"] = ts.dt.date

    # Total observations
    n_total = len(df)
    n_valid_ts  = ts.notna().sum()
    n_valid_wl  = wl.notna().sum()
    n_missing_wl = wl.isna().sum()

    # Date range
    obs_dates = sorted(df["_date"].dropna().unique())
    n_obs_days = len(obs_dates)
    if not obs_dates:
        continue
    obs_start = obs_dates[0]
    obs_end   = obs_dates[-1]
    cal_days_span = (obs_end - obs_start).days + 1
    pct_coverage = round(100 * n_obs_days / cal_days_span, 1)

    # Daily aggregation: max, min, mean (using all obs on that day)
    daily = df.groupby("_date")["_wl"].agg(
        d_max="max", d_min="min", d_mean="mean", d_count="count"
    ).reset_index()
    daily["d_last"] = df.groupby("_date")["_wl"].last().values  # last obs of day

    daily_valid = daily[daily["d_max"].notna()]
    n_daily_valid = len(daily_valid)

    # Daily obs count distribution (how many readings per day)
    median_obs_per_day = float(daily["d_count"].median())
    pct_days_full_hourly = round(100*(daily["d_count"] >= 20).mean(), 1)  # >= 20 obs/day ~= hourly

    # Gaps: consecutive observation days vs calendar days
    gaps = []
    for i in range(1, len(obs_dates)):
        gap = (obs_dates[i] - obs_dates[i-1]).days - 1
        if gap > 0:
            gaps.append(gap)
    n_gap_periods = len(gaps)
    max_gap_days  = max(gaps) if gaps else 0
    total_gap_days = sum(gaps)

    # Next-day WL pairs: day D and day D+1 both have valid daily WL
    obs_date_set = set(obs_dates)
    n_nextday_pairs = sum(1 for d in obs_dates
                          if (d + timedelta(days=1)) in obs_date_set)

    # Seasons covered (count distinct monsoon seasons: Jun-Sep)
    years = sorted(set(d.year for d in obs_dates))
    monsoon_years = [y for y in years
                     if any(d.year == y and 6 <= d.month <= 9 for d in obs_dates)]
    n_monsoon_seasons = len(monsoon_years)

    # Warning/Danger levels from INDOFLOODS metadata
    gauge_num = GAUGE_MAP.get(label)
    warn_lvl = danger_lvl = None
    if gauge_num:
        m = meta[meta["gauge_num"] == gauge_num]
        if len(m):
            warn_lvl   = m.iloc[0].get("Warning Level", None)
            danger_lvl = m.iloc[0].get("Danger Level", None)

    # WL range in data
    wl_all_min = float(wl.min()) if wl.notna().any() else None
    wl_all_max = float(wl.max()) if wl.notna().any() else None

    print(f"\n{label}")
    print(f"  Station:{station_name}  River:{river}  Lat:{cwc_lat}  Lon:{cwc_lon}")
    print(f"  Rows:{n_total}  ValidTS:{n_valid_ts}  ValidWL:{n_valid_wl}  MissingWL:{n_missing_wl}")
    print(f"  Obs days:{n_obs_days} / {cal_days_span} cal days = {pct_coverage}%")
    print(f"  Median obs/day:{median_obs_per_day:.1f}  PctDays>=20obs:{pct_days_full_hourly}%")
    print(f"  Gaps: {n_gap_periods} periods, max={max_gap_days}d, total={total_gap_days}d")
    print(f"  Next-day pairs:{n_nextday_pairs}  Monsoon seasons:{n_monsoon_seasons}({monsoon_years})")
    print(f"  WL range: {wl_all_min} - {wl_all_max} m")
    print(f"  Warning level:{warn_lvl}  Danger level:{danger_lvl}")

    rows.append({
        "label":               label,
        "station_name":        station_name,
        "gauge_num":           gauge_num,
        "river":               river,
        "basin":               basin,
        "cwc_lat":             cwc_lat,
        "cwc_lon":             cwc_lon,
        "total_rows":          n_total,
        "valid_timestamps":    int(n_valid_ts),
        "valid_wl_readings":   int(n_valid_wl),
        "missing_wl_readings": int(n_missing_wl),
        "obs_days":            n_obs_days,
        "calendar_days_span":  cal_days_span,
        "pct_day_coverage":    pct_coverage,
        "median_obs_per_day":  round(median_obs_per_day, 1),
        "pct_days_full_hourly": pct_days_full_hourly,
        "gap_periods":         n_gap_periods,
        "max_gap_days":        max_gap_days,
        "total_gap_days":      total_gap_days,
        "nextday_wl_pairs":    n_nextday_pairs,
        "monsoon_seasons":     n_monsoon_seasons,
        "monsoon_years":       " ".join(str(y) for y in monsoon_years),
        "wl_min_m":            round(wl_all_min, 2) if wl_all_min else None,
        "wl_max_m":            round(wl_all_max, 2) if wl_all_max else None,
        "warning_level_m":     warn_lvl,
        "danger_level_m":      danger_lvl,
        "daily_aggregation_note": "max/min/mean/last from hourly obs; no future-info used if issuance < 23:30",
    })

fieldnames = list(rows[0].keys())
with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(rows)

print(f"\nWritten: {OUT_CSV}  ({len(rows)} rows)")
