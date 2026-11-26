"""
task3_occurrence_labels.py
Derives daily flood-occurrence labels from INDOFLOODS event intervals.
For verified stations only. Counts positive calendar days, event-day
autocorrelation structure, overlaps, and CWC coverage intersection.
Outputs: daily_occurrence_label_feasibility.csv
"""
import os, csv
import pandas as pd
import numpy as np
from datetime import timedelta

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
EVENTS_CSV   = os.path.join(BASE, "data", "raw", "indofloods", "floodevents_indofloods.csv")
CWC_DIR      = os.path.join(BASE, "data", "raw", "cwc")
OUT_CSV      = os.path.join(BASE, "reports", "data_research", "daily_occurrence_label_feasibility.csv")

TS_COL = "Data Acquisition Time"
TS_FMT = "%d-%m-%Y %H:%M"

events = pd.read_csv(EVENTS_CSV)
events["gauge_num"] = events["EventID"].str.extract(r"INDOFLOODS-gauge-(\d+)-").astype(int)
events["start_dt"]  = pd.to_datetime(events["Start Date"], errors="coerce")
events["end_dt"]    = pd.to_datetime(events["End Date"],   errors="coerce")
events["duration"]  = (events["end_dt"] - events["start_dt"]).dt.days + 1

# Verified stations only (CONFIRMED + PROBABLE from Task B)
STATIONS = {
    739: {"name": "Anandpur",    "files": ["cwc_wl_anandpur_baitarani_1991_2020.csv",
                                            "cwc_wl_anandpur_baitarani_2021_2025.csv"],
          "match": "PROBABLE"},
    727: {"name": "Jamsholaghat","files": ["cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv"],
          "match": "CONFIRMED"},
    759: {"name": "Jenapur",     "files": ["cwc_wl_jenapur_1991_2020.csv"],
          "match": "PROBABLE"},
    308: {"name": "Jamshedpur",  "files": ["cwc_wl_jamshedpur_subarnarekha_1991_2020.csv"],
          "match": "CONFIRMED"},
    694: {"name": "Akhuapada",   "files": ["cwc_wl_akhuapada_1991_2020.csv"],
          "match": "PROBABLE"},
    731: {"name": "Rajghat",     "files": ["cwc_wl_rajghat_subarnarekha_1991_2020.csv"],
          "match": "CONFIRMED"},
}

rows = []

for gauge_num, info in STATIONS.items():
    gev = events[(events["gauge_num"] == gauge_num)].dropna(subset=["start_dt","end_dt"])
    n_events = len(gev)

    # Collect all CWC observation dates across files
    obs_dates = set()
    for fn in info["files"]:
        path = os.path.join(CWC_DIR, fn)
        df = pd.read_csv(path, low_memory=False)
        ts = pd.to_datetime(df[TS_COL], format=TS_FMT, errors="coerce")
        obs_dates |= set(ts.dropna().dt.date)

    n_obs_days = len(obs_dates)
    obs_start = min(obs_dates) if obs_dates else None
    obs_end   = max(obs_dates) if obs_dates else None

    # Build flood-day set from event intervals
    flood_days_all = set()
    event_durations = []
    overlapping_pairs = 0
    uncertain_events = 0

    gev_sorted = gev.sort_values("start_dt").reset_index(drop=True)
    for i, (_, ev) in enumerate(gev_sorted.iterrows()):
        if pd.isna(ev["start_dt"]) or pd.isna(ev["end_dt"]):
            uncertain_events += 1
            continue
        dur = int(ev["duration"])
        if dur < 0:
            uncertain_events += 1
            continue
        event_durations.append(dur)
        s = ev["start_dt"].date()
        e = ev["end_dt"].date()
        d = s
        while d <= e:
            flood_days_all.add(d)
            d += timedelta(days=1)
        # Check overlap with previous event
        if i > 0:
            prev = gev_sorted.iloc[i-1]
            if not pd.isna(prev["end_dt"]) and prev["end_dt"] >= ev["start_dt"]:
                overlapping_pairs += 1

    # Flood days within CWC observation window
    flood_days_in_cwc = flood_days_all & obs_dates
    non_flood_in_cwc  = obs_dates - flood_days_all

    # For occurrence target: D is positive if D is a flood day and obs exists on D
    occ_positives_in_cwc = len(flood_days_in_cwc)
    occ_negatives_in_cwc = len(non_flood_in_cwc)

    # Consecutive event-day autocorrelation: 
    # Count runs (consecutive positive days within same event)
    # = sum of (duration - 1) per event (days after first that are auto-correlated)
    autocorr_days = sum(max(0, d - 1) for d in event_durations)
    # Fraction of positive days that are autocorrelated with the previous positive day
    autocorr_frac = autocorr_days / occ_positives_in_cwc if occ_positives_in_cwc > 0 else 0

    # Next-day occurrence pairs: (D in CWC, D+1 label)
    # D+1 label = 1 if D+1 is a flood day, 0 otherwise
    # Count valid pairs where D and D+1 both have observations
    obs_sorted = sorted(obs_dates)
    occ_pairs_total = 0
    occ_pairs_pos_label = 0
    for d in obs_sorted:
        d1 = d + timedelta(days=1)
        if d1 in obs_dates:
            occ_pairs_total += 1
            if d1 in flood_days_all:
                occ_pairs_pos_label += 1

    # Duration stats
    mean_dur = round(np.mean(event_durations), 2) if event_durations else 0
    max_dur  = max(event_durations) if event_durations else 0
    pct_1day = round(100 * sum(1 for d in event_durations if d == 1) / len(event_durations), 1) if event_durations else 0

    print(f"\nGauge {gauge_num} ({info['name']}) match={info['match']}")
    print(f"  Events: {n_events}  Uncertain: {uncertain_events}  Overlapping pairs: {overlapping_pairs}")
    print(f"  Duration: mean={mean_dur}d  max={max_dur}d  pct_1day={pct_1day}%")
    print(f"  Flood days (all history): {len(flood_days_all)}")
    print(f"  CWC obs days: {n_obs_days}  ({obs_start} -> {obs_end})")
    print(f"  Occ positives in CWC window: {occ_positives_in_cwc}")
    print(f"  Occ negatives in CWC window: {occ_negatives_in_cwc}")
    print(f"  Autocorrelated positive days (within-event): {autocorr_days}  fraction={autocorr_frac:.2f}")
    print(f"  Next-day pairs: {occ_pairs_total}  of which pos-label: {occ_pairs_pos_label}")

    rows.append({
        "gauge_num":           gauge_num,
        "station_name":        info["name"],
        "match_category":      info["match"],
        "total_events":        n_events,
        "uncertain_events":    uncertain_events,
        "overlapping_event_pairs": overlapping_pairs,
        "mean_event_duration_days": mean_dur,
        "max_event_duration_days":  max_dur,
        "pct_single_day_events":    pct_1day,
        "flood_days_all_history":   len(flood_days_all),
        "cwc_obs_days":        n_obs_days,
        "cwc_start":           str(obs_start),
        "cwc_end":             str(obs_end),
        "occ_positive_days_in_cwc":  occ_positives_in_cwc,
        "occ_negative_days_in_cwc":  occ_negatives_in_cwc,
        "autocorr_within_event_days": autocorr_days,
        "autocorr_fraction":          round(autocorr_frac, 3),
        "nextday_pairs_total":         occ_pairs_total,
        "nextday_pairs_pos_label":     occ_pairs_pos_label,
        "pos_rate_pct":               round(100*occ_pairs_pos_label/occ_pairs_total,3) if occ_pairs_total else 0,
    })

fieldnames = list(rows[0].keys())
with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(rows)

print(f"\nWritten: {OUT_CSV}  ({len(rows)} rows)")
