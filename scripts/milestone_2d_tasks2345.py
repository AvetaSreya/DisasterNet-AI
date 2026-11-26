"""
milestone_2d_tasks2345.py
Tasks 2, 3, 4, 5:
  Task 2 — Daily aggregation comparison (all 4 definitions)
  Task 3 — Regression pair feasibility per station
  Task 4 — Threshold audit
  Task 5 — Anomaly investigation (Anandpur 944.51m)
"""
import os, csv, json
import pandas as pd
import numpy as np
from datetime import timedelta, date

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
CWC_DIR  = os.path.join(BASE, "data", "raw", "cwc")
OUT_AGG  = os.path.join(BASE, "reports", "data_research", "milestone_2d_daily_aggregation_comparison.csv")
OUT_PAIR = os.path.join(BASE, "reports", "data_research", "milestone_2d_regression_pair_feasibility.csv")
OUT_THR  = os.path.join(BASE, "reports", "data_research", "milestone_2d_threshold_audit.csv")

TS_COL = "Data Acquisition Time"
WL_COL = "River Water Level Telemetry Hourly (meter)"
TS_FMT = "%d-%m-%Y %H:%M"

METADATA_CSV = os.path.join(BASE, "data", "raw", "indofloods", "metadata_indofloods.csv")
meta = pd.read_csv(METADATA_CSV)
meta["gauge_num"] = meta["GaugeID"].str.extract(r"INDOFLOODS-gauge-(\d+)").astype(int)
events_df = pd.read_csv(os.path.join(BASE, "data", "raw", "indofloods", "floodevents_indofloods.csv"))
events_df["gauge_num"] = events_df["EventID"].str.extract(r"INDOFLOODS-gauge-(\d+)-").astype(int)
events_df["start_dt"]  = pd.to_datetime(events_df["Start Date"], errors="coerce")
events_df["end_dt"]    = pd.to_datetime(events_df["End Date"],   errors="coerce")

# Verified usable stations (CONFIRMED + PROBABLE) — exclude REJECTED and UNRESOLVED for labelling
# Adityapur files included as REJECTED (kept for WL observations, no event labels)
STATION_FILES = {
    "Anandpur_1991_2020":    ("cwc_wl_anandpur_baitarani_1991_2020.csv",        739, "PROBABLE",   "Baitarani",    "Brahmani and Baitarni"),
    "Anandpur_2021_2025":    ("cwc_wl_anandpur_baitarani_2021_2025.csv",         739, "PROBABLE",   "Baitarani",    "Brahmani and Baitarni"),
    "Jamsholaghat":          ("cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv",  727, "CONFIRMED",  "Subarnarekha", "Subernarekha"),
    "Jenapur":               ("cwc_wl_jenapur_1991_2020.csv",                   759, "PROBABLE",   "Brahmani",     "Brahmani and Baitarni"),
    "Jamshedpur":            ("cwc_wl_jamshedpur_subarnarekha_1991_2020.csv",   308, "CONFIRMED",  "Subarnarekha", "Subernarekha"),
    "Akhuapada":             ("cwc_wl_akhuapada_1991_2020.csv",                 694, "PROBABLE",   "Baitarani",    "Brahmani and Baitarni"),
    "Rajghat":               ("cwc_wl_rajghat_subarnarekha_1991_2020.csv",      731, "CONFIRMED",  "Subarnarekha", "Subernarekha"),
    "Govindpur":             ("cwc_wl_govindpur_burhabalang_1991_2020.csv",     707, "UNRESOLVED", "Burhabalang",  "Subernarekha"),
    "Adityapur_1991_2020":   ("cwc_wl_adityapur_subarnarekha_1991_2020.csv",   None,"REJECTED",   "Subarnarekha", "Subernarekha"),
    "Adityapur_2021_2025":   ("cwc_wl_adityapur_subarnarekha_2021_2025.csv",   None,"REJECTED",   "Subarnarekha", "Subernarekha"),
}

# Fixed observation time candidates: check if 06:00, 08:30, 23:30 exist regularly
FIXED_TIMES = ["06:00", "08:30", "17:30", "23:30"]

agg_rows  = []
pair_rows = []
thr_rows  = []

for label, (fn, gauge_num, match_cat, river, basin) in STATION_FILES.items():
    path = os.path.join(CWC_DIR, fn)
    print(f"\n{'='*60}\n{label}  match={match_cat}")

    df = pd.read_csv(path, low_memory=False)
    station_name = df["Station"].iloc[0]

    ts = pd.to_datetime(df[TS_COL], format=TS_FMT, errors="coerce")
    wl = pd.to_numeric(df[WL_COL], errors="coerce")
    df["_ts"] = ts
    df["_wl"] = wl
    df["_date"] = ts.dt.date
    df["_time"] = ts.dt.strftime("%H:%M")

    # Remove known spike for Anandpur 2021-2025 for aggregation analysis
    # (flag it, don't delete — but note exclusion in aggregation)
    spike_mask = (label == "Anandpur_2021_2025") & (df["_wl"] > 500)
    n_spike_excl = int(spike_mask.sum())
    df_clean = df[~spike_mask].copy()  # for aggregation only

    obs_dates = sorted(df_clean["_date"].dropna().unique())
    n_obs_days = len(obs_dates)
    obs_start = obs_dates[0]  if obs_dates else None
    obs_end   = obs_dates[-1] if obs_dates else None
    if not obs_dates: continue

    # --- INDOFLOODS threshold ---
    indo_warn = indo_danger = None
    if gauge_num:
        m = meta[meta["gauge_num"] == gauge_num]
        if len(m):
            indo_warn   = m.iloc[0].get("Warning Level", None)
            indo_danger = m.iloc[0].get("Danger Level", None)

    # ── TASK 4: Threshold audit ──────────────────────────────────────
    # Check if warning == danger (Akhuapada special case)
    warn_eq_danger = (indo_warn is not None and indo_danger is not None
                      and float(indo_warn) == float(indo_danger))
    threshold_note = ""
    if indo_warn is None:
        threshold_note = "No INDOFLOODS match — thresholds unavailable"
    elif warn_eq_danger:
        threshold_note = "Warning level equals danger level (possible metadata issue)"
    else:
        # Check if any observed WL exceeds the danger level
        exceedances = (df_clean["_wl"] > float(indo_danger)).sum() if indo_danger else 0
        threshold_note = f"Danger level exceeded {exceedances} times in CWC data"

    thr_rows.append({
        "station_label":    label,
        "station_name":     station_name,
        "gauge_num":        gauge_num if gauge_num else "",
        "match_category":   match_cat,
        "river":            river,
        "basin":            basin,
        "warning_level_m":  indo_warn if indo_warn is not None else "",
        "danger_level_m":   indo_danger if indo_danger is not None else "",
        "source":           "INDOFLOODS metadata_indofloods.csv (Warning Level, Danger Level cols)",
        "threshold_date":   "unknown (INDOFLOODS release 2024/2025 — no historical revision data)",
        "warn_equals_danger": warn_eq_danger,
        "danger_exceedances_in_cwc": int((df_clean["_wl"] > float(indo_danger)).sum()) if indo_danger else "N/A",
        "threshold_note":   threshold_note,
        "can_compare_predicted_vs_threshold": "Yes" if (indo_warn is not None and not warn_eq_danger) else ("Caution" if warn_eq_danger else "No"),
    })

    # ── TASK 2: Daily aggregation ────────────────────────────────────
    daily = df_clean.groupby("_date")["_wl"].agg(
        d_max="max", d_min="min", d_mean="mean", d_count="count",
        d_std="std"
    ).reset_index()

    # Fixed-time observations: for each time slot, check coverage
    fixed_coverage = {}
    for t in FIXED_TIMES:
        sub = df_clean[df_clean["_time"] == t]
        days_with_fixed = sub["_date"].nunique()
        fixed_coverage[t] = round(100 * days_with_fixed / n_obs_days, 1)

    # Daily stats
    n_days_valid_max  = int(daily["d_max"].notna().sum())
    n_days_valid_mean = int(daily["d_mean"].notna().sum())
    n_days_valid_min  = int(daily["d_min"].notna().sum())
    n_days_lt3        = int((daily["d_count"] < 3).sum())
    n_days_lt6        = int((daily["d_count"] < 6).sum())
    n_days_ge20       = int((daily["d_count"] >= 20).sum())
    n_days_ge12       = int((daily["d_count"] >= 12).sum())

    # Best fixed time (highest coverage)
    best_time  = max(fixed_coverage, key=fixed_coverage.get)
    best_cov   = fixed_coverage[best_time]

    print(f"  Obs days:{n_obs_days}  ({obs_start}→{obs_end})")
    print(f"  Daily valid: max={n_days_valid_max} mean={n_days_valid_mean} min={n_days_valid_min}")
    print(f"  Days with <6 obs:{n_days_lt6}  <3 obs:{n_days_lt3}  >=20 obs:{n_days_ge20}")
    print(f"  Fixed-time coverage: {fixed_coverage}")
    print(f"  Best fixed time: {best_time} ({best_cov}%)")
    print(f"  Thresholds: Warning={indo_warn}  Danger={indo_danger}")

    agg_rows.append({
        "station_label": label,
        "station_name":  station_name,
        "gauge_num":     gauge_num if gauge_num else "",
        "match_category": match_cat,
        "obs_days_total": n_obs_days,
        "obs_start":     str(obs_start),
        "obs_end":       str(obs_end),
        "spike_rows_excluded": n_spike_excl,
        # Target A: daily max
        "A_daily_max_valid_days":    n_days_valid_max,
        "A_daily_max_excl_days":     n_obs_days - n_days_valid_max,
        "A_hydro_meaning":           "Peak stage on day — most relevant to flood threshold exceedance",
        "A_min_coverage_req":        ">=1 valid obs on day D",
        "A_leakage_risk":            "None if issuance before max occurs; unknown if max occurs after issuance",
        # Target B: daily mean
        "B_daily_mean_valid_days":   n_days_valid_mean,
        "B_daily_mean_excl_days":    n_obs_days - n_days_valid_mean,
        "B_hydro_meaning":           "Average stage — smoothed, less sensitive to peaks",
        "B_min_coverage_req":        ">=3 valid obs recommended; >=12 for representative mean",
        "B_days_lt3_obs":            n_days_lt3,
        "B_days_lt12_obs":           n_obs_days - n_days_ge12,
        "B_leakage_risk":            "High if issuance before end of day — daily mean requires all-day obs",
        # Target C: daily min
        "C_daily_min_valid_days":    n_days_valid_min,
        "C_hydro_meaning":           "Baseflow indicator — rarely flood-relevant; least useful target",
        "C_leakage_risk":            "Same as max — unknown when minimum occurs",
        # Target D: fixed time
        "D_best_fixed_time":         best_time,
        "D_best_fixed_time_coverage_pct": best_cov,
        "D_06_coverage_pct":         fixed_coverage["06:00"],
        "D_0830_coverage_pct":       fixed_coverage["08:30"],
        "D_1730_coverage_pct":       fixed_coverage["17:30"],
        "D_2330_coverage_pct":       fixed_coverage["23:30"],
        "D_leakage_risk":            "None if issuance after fixed time on D — last obs of D at 23:30 is safest",
        "D_recommendation":          "23:30 observation is best if available; otherwise use daily max as proxy",
    })

    # ── TASK 3: Regression pair feasibility ─────────────────────────
    obs_date_set = set(obs_dates)
    daily_max  = {d: float(daily[daily["_date"]==d]["d_max"].iloc[0]) for d in obs_dates
                  if not pd.isna(daily[daily["_date"]==d]["d_max"].iloc[0])}
    daily_mean = {d: float(daily[daily["_date"]==d]["d_mean"].iloc[0]) for d in obs_dates
                  if not pd.isna(daily[daily["_date"]==d]["d_mean"].iloc[0])}

    # Count valid D→D+1 pairs for each target
    pairs_max = pairs_mean = pairs_lag2 = pairs_lag3 = 0
    pairs_max_highwater = 0
    consecutive_sequences = []
    current_seq = 1
    for i, d in enumerate(obs_dates):
        d1 = d + timedelta(days=1)
        d_1 = d - timedelta(days=1)  # D-1 for lag
        d_2 = d - timedelta(days=2)
        d_3 = d - timedelta(days=3)

        if d1 in obs_date_set:
            if d in daily_max and d1 in daily_max:
                pairs_max += 1
                # High water: D max > warning level
                if indo_warn and daily_max[d] > float(indo_warn):
                    pairs_max_highwater += 1
            if d in daily_mean and d1 in daily_mean:
                pairs_mean += 1
            if d_1 in obs_date_set:
                pairs_lag2 += 1
            if d_2 in obs_date_set:
                pairs_lag3 += 1
            current_seq += 1
        else:
            if current_seq > 1:
                consecutive_sequences.append(current_seq)
            current_seq = 1
    if current_seq > 1:
        consecutive_sequences.append(current_seq)

    n_consec_seqs = len(consecutive_sequences)
    longest_consec = max(consecutive_sequences) if consecutive_sequences else 0
    median_consec  = round(float(np.median(consecutive_sequences)),1) if consecutive_sequences else 0

    # Flood seasons represented (Jun-Sep years with obs)
    flood_years = sorted(set(d.year for d in obs_dates if 6 <= d.month <= 9))
    n_flood_seasons = len(flood_years)

    # Count days with high-water obs (WL > warning)
    n_highwater_days = 0
    if indo_warn:
        daily_max_df = daily[daily["d_max"] > float(indo_warn)]
        n_highwater_days = len(daily_max_df)

    print(f"  Pairs max:{pairs_max}  mean:{pairs_mean}  lag2:{pairs_lag2}  lag3:{pairs_lag3}")
    print(f"  High-water pairs:{pairs_max_highwater}  High-water days:{n_highwater_days}")
    print(f"  Consecutive seqs:{n_consec_seqs}  longest:{longest_consec}  median:{median_consec}")
    print(f"  Flood seasons: {flood_years}")

    pair_rows.append({
        "station_label":        label,
        "station_name":         station_name,
        "gauge_num":            gauge_num if gauge_num else "",
        "match_category":       match_cat,
        "river":                river,
        "basin":                basin,
        "obs_days_total":       n_obs_days,
        "obs_start":            str(obs_start),
        "obs_end":              str(obs_end),
        "spike_excl":           n_spike_excl,
        "pairs_max_D_D1":       pairs_max,
        "pairs_mean_D_D1":      pairs_mean,
        "pairs_with_lag2":      pairs_lag2,
        "pairs_with_lag3":      pairs_lag3,
        "pairs_highwater_max":  pairs_max_highwater,
        "n_highwater_days":     n_highwater_days,
        "consecutive_seqs":     n_consec_seqs,
        "longest_consec_days":  longest_consec,
        "median_consec_days":   median_consec,
        "flood_seasons":        len(flood_years),
        "flood_years":          " ".join(str(y) for y in flood_years),
        "warning_level_m":      indo_warn if indo_warn else "",
        "danger_level_m":       indo_danger if indo_danger else "",
        "usable_for_regression": "Yes" if match_cat in ("CONFIRMED","PROBABLE") and pairs_max >= 50 else
                                  ("Limited" if match_cat in ("CONFIRMED","PROBABLE") and pairs_max > 0 else "No"),
    })

# Write all three CSVs
for out_path, rows, name in [
    (OUT_AGG,  agg_rows,  "aggregation"),
    (OUT_PAIR, pair_rows, "pair feasibility"),
    (OUT_THR,  thr_rows,  "threshold"),
]:
    if rows:
        with open(out_path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        print(f"\nWritten: {out_path}  ({len(rows)} rows) [{name}]")


# ── TASK 5: Anomaly investigation ────────────────────────────────────────────
print("\n" + "="*70)
print("TASK 5: ANOMALY INVESTIGATION — Anandpur 944.51 m")
anom_path = os.path.join(CWC_DIR, "cwc_wl_anandpur_baitarani_2021_2025.csv")
df_a = pd.read_csv(anom_path, low_memory=False)
df_a["_ts"] = pd.to_datetime(df_a[TS_COL], format=TS_FMT, errors="coerce")
df_a["_wl"] = pd.to_numeric(df_a[WL_COL], errors="coerce")
df_a_sorted = df_a.sort_values("_ts").reset_index(drop=True)

# Find the spike row
spike_idx = df_a_sorted[df_a_sorted["_wl"] > 500].index
print(f"Number of WL > 500 m rows: {len(spike_idx)}")
for idx in spike_idx:
    row = df_a_sorted.iloc[idx]
    print(f"\nSpike row (index {idx}):")
    print(f"  Timestamp: {row['_ts']}")
    print(f"  WL value: {row['_wl']} m")
    print(f"  Raw WL string: {row[WL_COL]!r}")

    # Context: 5 observations before and after
    start = max(0, idx-5)
    end   = min(len(df_a_sorted)-1, idx+5)
    ctx = df_a_sorted.iloc[start:end+1][[TS_COL,"_ts","_wl"]]
    print(f"\n  Context (±5 rows):")
    print(ctx.to_string(index=True))

    # Day statistics
    spike_date = row["_ts"].date()
    day_obs = df_a_sorted[df_a_sorted["_ts"].dt.date == spike_date]
    print(f"\n  All observations on {spike_date}:")
    print(day_obs[[TS_COL,"_wl"]].to_string(index=False))

    # Station WL range from 1991-2020 file (same station)
    df_b = pd.read_csv(os.path.join(CWC_DIR,"cwc_wl_anandpur_baitarani_1991_2020.csv"),low_memory=False)
    wl_b = pd.to_numeric(df_b[WL_COL], errors="coerce")
    print(f"\n  Anandpur 1991-2020 WL range: {wl_b.min():.2f} – {wl_b.max():.2f} m (danger={38.36} m)")
    print(f"  INDOFLOODS danger level (gauge-739): 38.36 m")
    print(f"  INDOFLOODS historical peak flood level (all events): {events_df[events_df['gauge_num']==739]['Peak Flood Level (m)'].max()}")

    # Check if 944.51 could be a decimal/encoding error
    # 944.51 → if misplaced decimal: 9.4451 m (plausible), or 94.451 m (not plausible)
    print(f"\n  Decimal-shift analysis:")
    print(f"    Original: 944.51 m")
    print(f"    /10 = 94.451 m (above danger 38.36 m — not plausible for Baitarani)")
    print(f"    /100 = 9.4451 m (below danger — plausible low-water reading)")
    print(f"    If exponent: 9.4451e1? No — doesn't match standard sensor format")

    # Previous and next non-spike readings
    non_spike = df_a_sorted[df_a_sorted["_wl"] < 100]
    before_spike = non_spike[non_spike["_ts"] < row["_ts"]].iloc[-1] if len(non_spike[non_spike["_ts"] < row["_ts"]]) else None
    after_spike  = non_spike[non_spike["_ts"] > row["_ts"]].iloc[0]  if len(non_spike[non_spike["_ts"] > row["_ts"]]) else None
    print(f"\n  Nearest non-spike readings:")
    print(f"    Before: {before_spike['_ts'] if before_spike is not None else 'N/A'}  WL={before_spike['_wl'] if before_spike is not None else 'N/A'} m")
    print(f"    After:  {after_spike['_ts']  if after_spike  is not None else 'N/A'}  WL={after_spike['_wl']  if after_spike  is not None else 'N/A'} m")

print("\nDone.")
