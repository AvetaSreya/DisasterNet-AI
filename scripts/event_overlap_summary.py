"""
event_overlap_summary.py — INDOFLOODS event verification and event-to-CWC observation
overlap analysis. Applies the leakage-safe labelling rule.

Label rule:
  Positive = day D where:
    1. CWC water-level observation exists on day D
    2. INDOFLOODS event STARTS on day D+1
    3. D is NOT in the exclusion zone (active event window + 2 recession days)

Outputs:
  - milestone_2c_review_package/event_overlap_summary.csv
  - Printed INDOFLOODS verification statistics
"""
import os, csv, sys
import pandas as pd
import numpy as np
from datetime import timedelta

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
PKG  = os.path.join(BASE, "reports", "data_research", "milestone_2c_review_package")
CWC_DIR  = os.path.join(PKG, "cwc_observations")

EVENTS_CSV   = os.path.join(PKG, "floodevents_indofloods.csv")
METADATA_CSV = os.path.join(PKG, "metadata_indofloods.csv")
OUT_CSV      = os.path.join(PKG, "event_overlap_summary.csv")

TS_COL = "Data Acquisition Time"
WL_COL = "River Water Level Telemetry Hourly (meter)"
TS_FMT = "%d-%m-%Y %H:%M"

GAUGE_IDS_14 = [130, 85, 739, 707, 768, 715, 724, 759, 308, 727, 731, 705, 694, 734]

# ── 1. Load INDOFLOODS events ───────────────────────────────────────────────
print("=" * 70)
print("INDOFLOODS EVENT VERIFICATION")
print("=" * 70)

events = pd.read_csv(EVENTS_CSV)
print(f"Total event rows: {len(events)}")

# Parse gauge ID from EventID  (format: INDOFLOODS-gauge-{N}-{event_number})
import re
events["gauge_num"] = events["EventID"].str.extract(r"INDOFLOODS-gauge-(\d+)-").astype(int)
print(f"Unique gauge IDs in event file: {events['gauge_num'].nunique()}")

# Duplicate EventIDs
dup_events = events["EventID"].duplicated().sum()
print(f"Duplicate EventIDs: {dup_events}")

# Parse event start dates
events["start_dt"] = pd.to_datetime(events["Start Date"], errors="coerce")
events["end_dt"]   = pd.to_datetime(events["End Date"],   errors="coerce")
nat_start = events["start_dt"].isna().sum()
nat_end   = events["end_dt"].isna().sum()
print(f"NaT Start Dates: {nat_start}  NaT End Dates: {nat_end}")
print(f"Event date range: {events['start_dt'].min().date()} -> {events['start_dt'].max().date()}")

# ── 2. Load metadata ────────────────────────────────────────────────────────
print()
print("=" * 70)
print("METADATA VERIFICATION")
print("=" * 70)
meta = pd.read_csv(METADATA_CSV)
print(f"Metadata rows (gauges): {len(meta)}")
meta["gauge_num"] = meta["GaugeID"].str.extract(r"INDOFLOODS-gauge-(\d+)").astype(int)
gauges_no_events = set(meta["gauge_num"]) - set(events["gauge_num"])
print(f"Gauges in metadata without events: {len(gauges_no_events)}")
print(f"  IDs: {sorted(gauges_no_events)[:20]} {'...' if len(gauges_no_events)>20 else ''}")

# ── 3. 14-gauge selection verification ─────────────────────────────────────
print()
print("=" * 70)
print("14-GAUGE WATERSHED STATION VERIFICATION")
print("=" * 70)
meta14 = meta[meta["gauge_num"].isin(GAUGE_IDS_14)].copy()
print(f"Gauges matched in metadata: {len(meta14)}")
ev14 = events[events["gauge_num"].isin(GAUGE_IDS_14)].copy()
ev14_summary = (ev14.groupby("gauge_num")["start_dt"]
                .agg(event_count="count", earliest="min", latest="max")
                .reset_index())
print(f"\nPer-gauge event counts:")
print(f"{'GaugeID':>10}  {'Station':<30}  {'Basin':<35}  {'Events':>6}  {'Earliest':>12}  {'Latest':>12}")
for _, row in meta14.merge(ev14_summary, on="gauge_num", how="left").iterrows():
    n = int(row["event_count"]) if not pd.isna(row.get("event_count")) else 0
    earliest = str(row["earliest"].date()) if not pd.isna(row.get("earliest")) else "—"
    latest   = str(row["latest"].date())   if not pd.isna(row.get("latest"))   else "—"
    print(f"{row['gauge_num']:>10}  {str(row['Station']):<30}  {str(row['Basin']):<35}  {n:>6}  {earliest:>12}  {latest:>12}")

# ── 4. CWC station mapping ──────────────────────────────────────────────────
# Map CWC files -> INDOFLOODS gauge numbers, based on confirmed matches from prior audit
CWC_MAP = {
    "cwc_wl_anandpur_baitarani_1991_2020.csv":        (739, "Anandpur",           "exact coord match"),
    "cwc_wl_anandpur_baitarani_2021_2025.csv":        (739, "Anandpur 2021-25",   "exact coord match"),
    "cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv": (727, "Jamsholaghat",       "exact coord match"),
    "cwc_wl_govindpur_burhabalang_1991_2020.csv":     (707, "Govindpur NH5",      "exact coord match"),
    "cwc_wl_rajghat_subarnarekha_1991_2020.csv":      (731, "Rajghat",            "exact coord match"),
    "cwc_wl_jamshedpur_subarnarekha_1991_2020.csv":   (308, "Jamshedpur",         "exact coord match"),
    "cwc_wl_adityapur_subarnarekha_1991_2020.csv":    (308, "Adityapur (proxy)",  "4.8 km proxy, same river"),
    "cwc_wl_adityapur_subarnarekha_2021_2025.csv":    (308, "Adityapur 2021-25",  "4.8 km proxy, same river"),
    "cwc_wl_jenapur_1991_2020.csv":                   (759, "Jenapur",            "exact coord match"),
    "cwc_wl_akhuapada_1991_2020.csv":                 (694, "Akhuapada",          "exact coord match"),
}

# ── 5. Event-overlap analysis per CWC file ──────────────────────────────────
print()
print("=" * 70)
print("EVENT-TO-CWC OBSERVATION OVERLAP ANALYSIS")
print("=" * 70)

# Collect per-gauge results (accumulate across multiple files for same gauge)
gauge_results = {}

for fn in sorted(os.listdir(CWC_DIR)):
    if not fn.endswith(".csv"):
        continue
    if fn not in CWC_MAP:
        continue
    gauge_num, cwc_label, match_basis = CWC_MAP[fn]
    path = os.path.join(CWC_DIR, fn)

    df = pd.read_csv(path, low_memory=False)
    station_name = df["Station"].iloc[0] if "Station" in df.columns else "UNKNOWN"
    river   = df["River"].iloc[0]  if "River"  in df.columns else "UNKNOWN"
    basin   = df["Basin"].iloc[0]  if "Basin"  in df.columns else "UNKNOWN"
    state   = df["State"].iloc[0]  if "State"  in df.columns else "UNKNOWN"

    # Parse timestamps -> date set
    ts = pd.to_datetime(df[TS_COL], format=TS_FMT, errors="coerce")
    obs_dates = set(ts.dropna().dt.date)
    obs_start = min(obs_dates) if obs_dates else None
    obs_end   = max(obs_dates) if obs_dates else None

    # Get events for this gauge
    gev = ev14[ev14["gauge_num"] == gauge_num].copy()
    gev = gev.dropna(subset=["start_dt", "end_dt"])
    n_events_total = len(gev)

    # Events whose start date falls within observation window
    if obs_start and obs_end:
        obs_start_dt = pd.Timestamp(obs_start)
        obs_end_dt   = pd.Timestamp(obs_end)
        gev_in_window = gev[
            (gev["start_dt"] >= obs_start_dt) & (gev["start_dt"] <= obs_end_dt)
        ]
    else:
        gev_in_window = gev.iloc[0:0]

    n_in_window = len(gev_in_window)

    # Build exclusion zone: union of [event_start, event_end + 2 recession days]
    exclusion_dates = set()
    for _, ev in gev.iterrows():
        s = ev["start_dt"].date()
        # Recession = event end + 2 days; if end is NaT use start
        e_raw = ev["end_dt"].date() if not pd.isna(ev["end_dt"]) else s
        e = e_raw + timedelta(days=2)
        d = s
        while d <= e:
            exclusion_dates.add(d)
            d += timedelta(days=1)

    # For each event in window, check if D (day before event start) has an observation
    # and D is not in exclusion zone
    valid_positives = []
    events_checked_detail = []
    for _, ev in gev_in_window.iterrows():
        event_start = ev["start_dt"].date()
        D = event_start - timedelta(days=1)
        has_obs_D   = D in obs_dates
        in_excl     = D in exclusion_dates
        is_positive = has_obs_D and not in_excl
        valid_positives.append(D) if is_positive else None
        events_checked_detail.append((event_start, D, has_obs_D, in_excl, is_positive))

    n_positives = len(valid_positives)

    # Defensible negatives: days with obs, not in exclusion zone, not a valid-positive day
    # (count the observation DAYS, not timestamps)
    positive_days = set(valid_positives)
    defensible_neg_days = obs_dates - exclusion_dates - positive_days
    n_negatives = len(defensible_neg_days)

    print(f"\n  File: {fn}")
    print(f"    CWC station: {station_name}  River: {river}  Basin: {basin}")
    print(f"    Gauge: {gauge_num}  Obs window: {obs_start} -> {obs_end}  Obs days: {len(obs_dates)}")
    print(f"    Total events for gauge: {n_events_total}  In obs window: {n_in_window}")
    print(f"    Event detail:")
    for event_start, D, has_obs_D, in_excl, is_pos in events_checked_detail:
        flag = "POSITIVE" if is_pos else ("NO_OBS_D" if not has_obs_D else "IN_EXCL")
        print(f"      EventStart={event_start}  D-1={D}  hasObs={has_obs_D}  excl={in_excl}  -> {flag}")
    print(f"    Valid positives: {n_positives}  Defensible negatives: {n_negatives}")

    # Accumulate per-gauge (some gauges have multiple files)
    key = (gauge_num, cwc_label, match_basis)
    if key not in gauge_results:
        gauge_results[key] = {
            "gauge_id": f"INDOFLOODS-gauge-{gauge_num}",
            "gauge_num": gauge_num,
            "cwc_station": cwc_label,
            "match_basis": match_basis,
            "basin": basin,
            "river": river,
            "station_name_cwc": station_name,
            "total_events": n_events_total,
            "observation_start": str(obs_start),
            "observation_end":   str(obs_end),
            "events_in_observation_period": n_in_window,
            "valid_positive_examples": n_positives,
            "defensible_negative_examples": n_negatives,
            "positive_dates": ", ".join(str(d) for d in sorted(valid_positives)),
            "unresolved_issues": "",
        }
    else:
        # Merge: extend obs window, accumulate positives and negatives
        r = gauge_results[key]
        r["observation_end"] = str(max(pd.to_datetime(r["observation_end"]).date(), obs_end))
        r["events_in_observation_period"] += n_in_window
        r["valid_positive_examples"] += n_positives
        r["defensible_negative_examples"] += n_negatives
        if valid_positives:
            existing = r["positive_dates"]
            new_dates = ", ".join(str(d) for d in sorted(valid_positives))
            r["positive_dates"] = (existing + "; " + new_dates).strip("; ")

# Note known issues
if (308, "Jamshedpur", "exact coord match") in gauge_results:
    gauge_results[(308, "Jamshedpur", "exact coord match")]["unresolved_issues"] = \
        "19/20 events pre-2014, outside CKAN coverage; Adityapur proxy starts 2019-06-12 — no Jamshedpur events in that window"
if (308, "Adityapur (proxy)", "4.8 km proxy, same river") in gauge_results:
    gauge_results[(308, "Adityapur (proxy)", "4.8 km proxy, same river")]["unresolved_issues"] = \
        "Proxy station; not an exact match; cwc_obs_days=1365 in feasibility CSV reflects 2021-2025 Adityapur, not Jamshedpur 1991-2020 (674 days) — KNOWN INCONSISTENCY"

# ── 6. Write CSV ────────────────────────────────────────────────────────────
fieldnames = [
    "gauge_id","gauge_num","cwc_station","match_basis","basin","river","station_name_cwc",
    "total_events","observation_start","observation_end",
    "events_in_observation_period","valid_positive_examples","defensible_negative_examples",
    "positive_dates","unresolved_issues"
]
with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
    w.writeheader()
    for row in gauge_results.values():
        w.writerow(row)

print()
print("=" * 70)
print("SUMMARY")
print("=" * 70)
total_pos = sum(r["valid_positive_examples"] for r in gauge_results.values())
total_neg = sum(r["defensible_negative_examples"] for r in gauge_results.values())
print(f"Total valid positive examples (across all files): {total_pos}")
print(f"Total defensible negative examples (across all files): {total_neg}")
print(f"\nWritten: {OUT_CSV}  ({len(gauge_results)} rows)")
