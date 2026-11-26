import os
import statistics
import pandas as pd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
CWC_DIR = os.path.join(BASE_DIR, "data", "raw", "cwc")
INDO_META_PATH = os.path.join(BASE_DIR, "data", "raw", "indofloods", "metadata_indofloods.csv")
OUT_CSV = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2d_1_aggregation_coverage_comparison.csv")

TIME_COL = "Data Acquisition Time"
WL_COL = "River Water Level Telemetry Hourly (meter)"

STATIONS = [
    ("Anandpur", "INDOFLOODS-gauge-739", ["cwc_wl_anandpur_baitarani_1991_2020.csv", "cwc_wl_anandpur_baitarani_2021_2025.csv"]),
    ("Jamsholaghat", "INDOFLOODS-gauge-727", ["cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv"]),
    ("Jenapur", "INDOFLOODS-gauge-759", ["cwc_wl_jenapur_1991_2020.csv"]),
    ("Jamshedpur", "INDOFLOODS-gauge-308", ["cwc_wl_jamshedpur_subarnarekha_1991_2020.csv"]),
    ("Akhuapada", "INDOFLOODS-gauge-694", ["cwc_wl_akhuapada_1991_2020.csv"]),
    ("Rajghat", "INDOFLOODS-gauge-731", ["cwc_wl_rajghat_subarnarekha_1991_2020.csv"]),
]

POLICIES = [
    ("ge_1_obs", 1),
    ("ge_12_obs", 12),
    ("ge_18_obs", 18),
    ("ge_20_obs", 20),
    ("ge_75pct_24", 18),
]

def consecutive_sequences(dates_sorted):
    if not dates_sorted:
        return []
    lens = []
    cur = 1
    for i in range(1, len(dates_sorted)):
        if (dates_sorted[i] - dates_sorted[i - 1]).days == 1:
            cur += 1
        else:
            lens.append(cur)
            cur = 1
    lens.append(cur)
    return lens

def main():
    indo = pd.read_csv(INDO_META_PATH).set_index("GaugeID")
    rows = []

    for station, gid, fnames in STATIONS:
        warn_lvl = float(indo.loc[gid, "Warning Level"])
        high_thresh = warn_lvl + 10.0

        parts = []
        for fn in fnames:
            df = pd.read_csv(os.path.join(CWC_DIR, fn))
            df["ts"] = pd.to_datetime(df[TIME_COL], format="%d-%m-%Y %H:%M", errors="coerce")
            df["wl"] = pd.to_numeric(df[WL_COL], errors="coerce")
            med = float(df["wl"].median())
            low_thresh = med - 10.0
            valid = df[(df["wl"] > 0.0) & (df["wl"] >= low_thresh) & (df["wl"] <= high_thresh)].copy()
            valid["date"] = valid["ts"].dt.date
            parts.append(valid[["date", "wl"]])

        all_valid = pd.concat(parts, ignore_index=True)
        daily = all_valid.groupby("date", as_index=False).agg(
            daily_max=("wl", "max"),
            obs_count=("wl", "count"),
        )
        daily["month"] = pd.to_datetime(daily["date"]).dt.month
        daily["is_monsoon"] = daily["month"].isin([6, 7, 8, 9])
        daily["above_warning"] = daily["daily_max"] > warn_lvl

        total_qc_days = len(daily)
        total_hw_days = int(daily["above_warning"].sum())

        for pol_name, min_obs in POLICIES:
            sub = daily[daily["obs_count"] >= min_obs].sort_values("date")
            dates_sorted = list(sub["date"])
            n_valid = len(sub)
            n_excl = total_qc_days - n_valid
            ret_pct = round(100.0 * n_valid / total_qc_days, 2) if total_qc_days else 0.0
            n_pairs = sum(1 for i in range(1, len(dates_sorted)) if (dates_sorted[i] - dates_sorted[i - 1]).days == 1)
            hw_ret = int(sub["above_warning"].sum())
            hw_excl = total_hw_days - hw_ret
            monsoon_ret = int(sub["is_monsoon"].sum())
            non_monsoon_ret = n_valid - monsoon_ret
            seqs = consecutive_sequences(dates_sorted)

            rows.append({
                "station_label": station,
                "policy": pol_name,
                "min_obs_required": min_obs,
                "total_qc_obs_days": total_qc_days,
                "valid_daily_records": n_valid,
                "excluded_days": n_excl,
                "retention_pct": ret_pct,
                "next_day_pairs": n_pairs,
                "highwater_days_retained": hw_ret,
                "highwater_days_excluded": hw_excl,
                "monsoon_days_retained": monsoon_ret,
                "non_monsoon_days_retained": non_monsoon_ret,
                "n_continuous_sequences": len(seqs),
                "max_seq_len_days": max(seqs) if seqs else 0,
                "median_seq_len_days": round(statistics.median(seqs), 1) if seqs else 0.0,
            })

    out_df = pd.DataFrame(rows)
    out_df.to_csv(OUT_CSV, index=False)
    print(out_df[["station_label", "policy", "valid_daily_records", "excluded_days", "retention_pct", "next_day_pairs", "highwater_days_retained", "highwater_days_excluded"]].to_string(index=False))

if __name__ == "__main__":
    main()
