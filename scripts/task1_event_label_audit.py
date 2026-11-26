"""
task1_event_label_audit.py
Inspects INDOFLOODS event structure and CWC data to understand:
- How INDOFLOODS defines event start/end
- Event-vs-positive-day count discrepancy
- Daily occurrence label derivability
- Negative label reliability
Outputs a JSON summary used by the report writer.
"""
import os, json
import pandas as pd
import numpy as np
from datetime import timedelta

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
EVENTS_CSV   = os.path.join(BASE, "data", "raw", "indofloods", "floodevents_indofloods.csv")
METADATA_CSV = os.path.join(BASE, "data", "raw", "indofloods", "metadata_indofloods.csv")
CWC_DIR      = os.path.join(BASE, "data", "raw", "cwc")
OUT_JSON     = os.path.join(BASE, "reports", "data_research", "task1_event_audit_data.json")

TS_COL = "Data Acquisition Time"
TS_FMT = "%d-%m-%Y %H:%M"

events = pd.read_csv(EVENTS_CSV)
meta   = pd.read_csv(METADATA_CSV)
events["gauge_num"]  = events["EventID"].str.extract(r"INDOFLOODS-gauge-(\d+)-").astype(int)
events["start_dt"]   = pd.to_datetime(events["Start Date"], errors="coerce")
events["end_dt"]     = pd.to_datetime(events["End Date"],   errors="coerce")
events["duration"]   = (events["end_dt"] - events["start_dt"]).dt.days + 1
meta["gauge_num"]    = meta["GaugeID"].str.extract(r"INDOFLOODS-gauge-(\d+)").astype(int)

# Verified matched gauges from Task B (CONFIRMED + PROBABLE only)
MATCHED = {
    739: ("Anandpur", "cwc_wl_anandpur_baitarani_1991_2020.csv", "PROBABLE"),
    727: ("Jamsholaghat", "cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv", "CONFIRMED"),
    759: ("Jenapur",     "cwc_wl_jenapur_1991_2020.csv", "PROBABLE"),
    308: ("Jamshedpur",  "cwc_wl_jamshedpur_subarnarekha_1991_2020.csv", "CONFIRMED"),
    # 707 UNRESOLVED — excluded from confirmed positives
    # 694 Akhuapada — PROBABLE but zero events in CWC window
    # 731 Rajghat — CONFIRMED but zero events in CWC window
}

results = {}

# --- Global event stats ---
ev_valid = events.dropna(subset=["start_dt","end_dt"])
dur_stats = ev_valid["duration"].describe()
print("=== Global INDOFLOODS event statistics ===")
print(f"Total events: {len(events)}")
print(f"Events with valid start+end: {len(ev_valid)}")
print(f"Duration stats (days):\n{dur_stats}")
print(f"Events with Duration=0: {(ev_valid['duration']==0).sum()}")
print(f"Events with Duration=1: {(ev_valid['duration']==1).sum()}")
print(f"Events with Duration>30: {(ev_valid['duration']>30).sum()}")

results["global"] = {
    "total_events": int(len(events)),
    "valid_start_end": int(len(ev_valid)),
    "duration_mean_days": round(float(dur_stats["mean"]),2),
    "duration_median_days": round(float(dur_stats["50%"]),2),
    "duration_min_days": int(dur_stats["min"]),
    "duration_max_days": int(dur_stats["max"]),
    "duration_1_day": int((ev_valid["duration"]==1).sum()),
    "duration_gt30_days": int((ev_valid["duration"]>30).sum()),
}

# --- Per matched-gauge analysis ---
per_gauge = []
for gauge_num, (station, cwc_file, match_cat) in MATCHED.items():
    gev = ev_valid[ev_valid["gauge_num"] == gauge_num].copy()
    n_events = len(gev)

    # Total positive calendar days (all days within event windows)
    all_event_days = set()
    for _, ev in gev.iterrows():
        s = ev["start_dt"].date()
        e = ev["end_dt"].date()
        d = s
        while d <= e:
            all_event_days.add(d)
            d += timedelta(days=1)

    # Overlapping events
    gev_sorted = gev.sort_values("start_dt")
    overlapping_pairs = 0
    for i in range(len(gev_sorted)-1):
        if gev_sorted.iloc[i]["end_dt"] >= gev_sorted.iloc[i+1]["start_dt"]:
            overlapping_pairs += 1

    # CWC window
    cwc_path = os.path.join(CWC_DIR, cwc_file)
    df = pd.read_csv(cwc_path, low_memory=False)
    ts = pd.to_datetime(df[TS_COL], format=TS_FMT, errors="coerce")
    obs_dates = set(ts.dropna().dt.date)
    cwc_start = min(obs_dates)
    cwc_end   = max(obs_dates)

    # Events in CWC window
    ev_in_window = gev[(gev["start_dt"].dt.date >= cwc_start) &
                       (gev["start_dt"].dt.date <= cwc_end)]
    n_in_window = len(ev_in_window)

    # Positive days (occurrence) in CWC window
    occ_days_in_window = all_event_days & obs_dates

    # Next-calendar-day onset positives (D where event starts D+1 and obs exists on D)
    onset_positives = []
    excl_set = set()
    for _, ev in gev.iterrows():
        s = ev["start_dt"].date()
        e = ev["end_dt"].date()
        d = s
        while d <= (e + timedelta(days=2)):
            excl_set.add(d)
            d += timedelta(days=1)

    for _, ev in ev_in_window.iterrows():
        D = ev["start_dt"].date() - timedelta(days=1)
        if D in obs_dates and D not in excl_set:
            onset_positives.append(D)

    # Next-day water-level pairs (consecutive observation days)
    obs_sorted = sorted(obs_dates)
    wl_pairs = sum(1 for i in range(len(obs_sorted)-1)
                   if (obs_sorted[i+1] - obs_sorted[i]).days == 1)

    print(f"\n--- Gauge {gauge_num} ({station}) ---")
    print(f"  Total events: {n_events}  In CWC window: {n_in_window}")
    print(f"  Total event-days: {len(all_event_days)}  In CWC window: {len(occ_days_in_window)}")
    print(f"  Overlapping event pairs: {overlapping_pairs}")
    print(f"  Onset positives (D): {len(onset_positives)}")
    print(f"  CWC obs days: {len(obs_dates)}  ({cwc_start} -> {cwc_end})")
    print(f"  WL consecutive day pairs: {wl_pairs}")

    per_gauge.append({
        "gauge_num": gauge_num,
        "station": station,
        "match_category": match_cat,
        "cwc_file": cwc_file,
        "total_events": n_events,
        "events_in_cwc_window": n_in_window,
        "total_event_days_all": len(all_event_days),
        "occ_positive_days_in_cwc_window": len(occ_days_in_window),
        "overlapping_event_pairs": overlapping_pairs,
        "onset_positive_D_count": len(onset_positives),
        "cwc_obs_days": len(obs_dates),
        "cwc_start": str(cwc_start),
        "cwc_end": str(cwc_end),
        "wl_consecutive_day_pairs": wl_pairs,
    })

results["per_gauge"] = per_gauge

# --- Duration distribution for matched gauges ---
matched_gauges = list(MATCHED.keys())
ev_matched = ev_valid[ev_valid["gauge_num"].isin(matched_gauges)]
print(f"\nMatched gauges event duration distribution:")
print(ev_matched["duration"].describe())
results["matched_duration_stats"] = {
    "mean": round(float(ev_matched["duration"].mean()),2),
    "median": round(float(ev_matched["duration"].median()),2),
    "max": int(ev_matched["duration"].max()),
    "pct_single_day": round(float((ev_matched["duration"]==1).mean()*100),1),
}

with open(OUT_JSON, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, default=str)
print(f"\nWritten: {OUT_JSON}")
