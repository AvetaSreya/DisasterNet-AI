"""
task_c_negative_audit.py — Task C: Negative-label validity audit.

For each CWC file, classifies every observation day into:
  - defensible_negative
  - uncertain_negative
  - excluded

Rules:
  - excluded: day is inside any INDOFLOODS event window + 2 recession days (for matched gauge)
  - uncertain_negative: station's INDOFLOODS event record is INCOMPLETE for that date
      (i.e., the gauge's INDOFLOODS data start/end date does not cover the observation date)
  - defensible_negative: not excluded, station event record covers that date,
      and no event starts on the following day

Outputs:
  reports/data_research/milestone_2c_1_negative_label_audit.csv  (per-file summary)
"""
import os, csv
import pandas as pd
import numpy as np
from datetime import timedelta, date

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
CWC_DIR      = os.path.join(BASE, "data", "raw", "cwc")
EVENTS_CSV   = os.path.join(BASE, "data", "raw", "indofloods", "floodevents_indofloods.csv")
METADATA_CSV = os.path.join(BASE, "data", "raw", "indofloods", "metadata_indofloods.csv")
OUT_CSV      = os.path.join(BASE, "reports", "data_research", "milestone_2c_1_negative_label_audit.csv")

TS_COL = "Data Acquisition Time"
TS_FMT = "%d-%m-%Y %H:%M"

events = pd.read_csv(EVENTS_CSV)
meta   = pd.read_csv(METADATA_CSV)
events["gauge_num"] = events["EventID"].str.extract(r"INDOFLOODS-gauge-(\d+)-").astype(int)
events["start_dt"]  = pd.to_datetime(events["Start Date"], errors="coerce")
events["end_dt"]    = pd.to_datetime(events["End Date"],   errors="coerce")
meta["gauge_num"]   = meta["GaugeID"].str.extract(r"INDOFLOODS-gauge-(\d+)").astype(int)

# CWC file -> (gauge_num, match_category, station_identity_note)
# Using Task B results:
CWC_MAP = {
    "cwc_wl_anandpur_baitarani_1991_2020.csv":        (739, "PROBABLE",    "Anandpur=Anandapur, 5m, Baitarani"),
    "cwc_wl_anandpur_baitarani_2021_2025.csv":        (739, "PROBABLE",    "Anandpur=Anandapur, 5m, Baitarani"),
    "cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv": (727, "CONFIRMED",   "Jamsholaghat, 4m, Subarnarekha"),
    "cwc_wl_govindpur_burhabalang_1991_2020.csv":     (707, "UNRESOLVED",  "Burhabalang vs Subernarekha discrepancy"),
    "cwc_wl_jenapur_1991_2020.csv":                   (759, "PROBABLE",    "Jenapur, 1202m, Brahmani"),
    "cwc_wl_jamshedpur_subarnarekha_1991_2020.csv":   (308, "CONFIRMED",   "Jamshedpur, 5m, Subarnarekha"),
    "cwc_wl_adityapur_subarnarekha_1991_2020.csv":    (308, "REJECTED",    "Adityapur is different station, 5120m"),
    "cwc_wl_adityapur_subarnarekha_2021_2025.csv":    (308, "REJECTED",    "Adityapur is different station, 5120m"),
    "cwc_wl_akhuapada_1991_2020.csv":                 (694, "PROBABLE",    "Akhuapada, Baitarani"),
    "cwc_wl_rajghat_subarnarekha_1991_2020.csv":      (731, "CONFIRMED",   "Rajghat, Subarnarekha"),
}

def build_exclusion_set(gauge_num):
    gev = events[events["gauge_num"] == gauge_num].dropna(subset=["start_dt", "end_dt"])
    excl = set()
    for _, ev in gev.iterrows():
        s = ev["start_dt"].date()
        e = ev["end_dt"].date() + timedelta(days=2)
        d = s
        while d <= e:
            excl.add(d)
            d += timedelta(days=1)
    return excl

def get_event_start_set(gauge_num):
    gev = events[events["gauge_num"] == gauge_num].dropna(subset=["start_dt"])
    return set(gev["start_dt"].dt.date)

def get_indo_data_range(gauge_num):
    m = meta[meta["gauge_num"] == gauge_num]
    if not len(m):
        return None, None
    m = m.iloc[0]
    # INDOFLOODS data range (from Start_date and End_date in metadata)
    try:
        s = pd.to_datetime(str(m["Start_date"]), errors="coerce")
        e = pd.to_datetime(str(m["End_date"]),   errors="coerce")
        return (s.date() if not pd.isna(s) else None,
                e.date() if not pd.isna(e) else None)
    except:
        return None, None

rows = []

for fn in sorted(os.listdir(CWC_DIR)):
    if not fn.endswith(".csv") or not fn.startswith("cwc_wl_"):
        continue
    if fn not in CWC_MAP:
        continue

    gauge_num, match_cat, match_note = CWC_MAP[fn]
    path = os.path.join(CWC_DIR, fn)

    df = pd.read_csv(path, low_memory=False)
    station_name = df["Station"].iloc[0] if "Station" in df.columns else "UNKNOWN"

    ts = pd.to_datetime(df[TS_COL], format=TS_FMT, errors="coerce")
    df["_date"] = ts.dt.date
    obs_days = set(df["_date"].dropna())
    n_obs_days = len(obs_days)
    obs_start = min(obs_days)
    obs_end   = max(obs_days)

    excl_set        = build_exclusion_set(gauge_num)
    event_start_set = get_event_start_set(gauge_num)
    indo_start, indo_end = get_indo_data_range(gauge_num)

    # Counts
    n_excl     = 0  # excluded: in event/recession window
    n_uncertain = 0  # observation date not covered by INDOFLOODS record period
    n_defensible = 0  # clean negatives
    n_positive_D = 0  # days that are labelled positive (D where event starts D+1)

    uncertain_reasons = []
    for d in sorted(obs_days):
        # Positive day: event starts on d+1
        d_plus_1 = d + timedelta(days=1)
        is_positive_D = d_plus_1 in event_start_set and d not in excl_set

        if is_positive_D:
            n_positive_D += 1
            continue  # not counted as negative

        if d in excl_set:
            n_excl += 1
            continue

        # Check whether INDOFLOODS event record covers this date
        if indo_start is None or indo_end is None:
            # No metadata date range available — uncertain
            n_uncertain += 1
            uncertain_reasons.append(f"no_indo_range:{d}")
            continue

        # If the observation date is BEFORE the INDOFLOODS data start,
        # we cannot confirm that no event occurred (record may be incomplete)
        if d < indo_start:
            n_uncertain += 1
            if len(uncertain_reasons) < 3:
                uncertain_reasons.append(f"before_indo_start:{d}")
            continue

        # If observation date is AFTER INDOFLOODS data end, same issue
        if d > indo_end:
            n_uncertain += 1
            if len(uncertain_reasons) < 3:
                uncertain_reasons.append(f"after_indo_end:{d}")
            continue

        # Station identity REJECTED -> negatives from this file are uncertain
        # (we can't confirm which station's events to exclude)
        if match_cat == "REJECTED":
            n_uncertain += 1
            continue

        # UNRESOLVED station -> negatives are uncertain
        if match_cat == "UNRESOLVED":
            n_uncertain += 1
            continue

        n_defensible += 1

    print(f"\n{fn}")
    print(f"  Gauge:{gauge_num}  Station:{station_name}  Match:{match_cat}")
    print(f"  Obs days:{n_obs_days}  ({obs_start} -> {obs_end})")
    print(f"  INDOFLOODS range: {indo_start} -> {indo_end}")
    print(f"  Excluded:{n_excl}  Uncertain:{n_uncertain}  Defensible:{n_defensible}  Positive-D:{n_positive_D}")
    if uncertain_reasons:
        print(f"  Sample uncertain reasons: {uncertain_reasons[:3]}")

    total_check = n_excl + n_uncertain + n_defensible + n_positive_D
    assert total_check == n_obs_days, f"Count mismatch: {total_check} != {n_obs_days}"

    rows.append({
        "cwc_file":           fn,
        "cwc_station":        station_name,
        "gauge_num":          gauge_num,
        "match_category":     match_cat,
        "match_note":         match_note,
        "obs_days_total":     n_obs_days,
        "obs_start":          obs_start,
        "obs_end":            obs_end,
        "indo_data_start":    indo_start,
        "indo_data_end":      indo_end,
        "excluded_days":      n_excl,
        "uncertain_negative_days": n_uncertain,
        "defensible_negative_days": n_defensible,
        "positive_D_days":    n_positive_D,
        "uncertainty_reasons": "; ".join(uncertain_reasons[:5]) if uncertain_reasons else "",
    })

# Summary
print("\n" + "="*70)
total_defensible = sum(r["defensible_negative_days"] for r in rows)
total_uncertain  = sum(r["uncertain_negative_days"]  for r in rows)
total_excl       = sum(r["excluded_days"]             for r in rows)
total_pos_D      = sum(r["positive_D_days"]           for r in rows)
print(f"TOTAL Defensible negatives: {total_defensible}")
print(f"TOTAL Uncertain negatives:  {total_uncertain}")
print(f"TOTAL Excluded days:        {total_excl}")
print(f"TOTAL Positive-D days:      {total_pos_D}")

fieldnames = ["cwc_file","cwc_station","gauge_num","match_category","match_note",
              "obs_days_total","obs_start","obs_end","indo_data_start","indo_data_end",
              "excluded_days","uncertain_negative_days","defensible_negative_days",
              "positive_D_days","uncertainty_reasons"]
with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(rows)

print(f"\nWritten: {OUT_CSV}  ({len(rows)} rows)")
