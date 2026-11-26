import os
import pandas as pd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
CWC_DIR = os.path.join(BASE_DIR, "data", "raw", "cwc")
INDO_META_PATH = os.path.join(BASE_DIR, "data", "raw", "indofloods", "metadata_indofloods.csv")
OUT_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_daily_max_water_level.csv")

TIME_COL = "Data Acquisition Time"
WL_COL = "River Water Level Telemetry Hourly (meter)"

STATIONS = [
    ("Anandpur", "739", "INDOFLOODS-gauge-739", ["cwc_wl_anandpur_baitarani_1991_2020.csv", "cwc_wl_anandpur_baitarani_2021_2025.csv"]),
    ("Jamsholaghat", "727", "INDOFLOODS-gauge-727", ["cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv"]),
    ("Jenapur", "759", "INDOFLOODS-gauge-759", ["cwc_wl_jenapur_1991_2020.csv"]),
    ("Jamshedpur", "308", "INDOFLOODS-gauge-308", ["cwc_wl_jamshedpur_subarnarekha_1991_2020.csv"]),
    ("Akhuapada", "694", "INDOFLOODS-gauge-694", ["cwc_wl_akhuapada_1991_2020.csv"]),
    ("Rajghat", "731", "INDOFLOODS-gauge-731", ["cwc_wl_rajghat_subarnarekha_1991_2020.csv"]),
]

def main():
    os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)
    indo = pd.read_csv(INDO_META_PATH).set_index("GaugeID")
    all_daily = []

    for station, gnum, gid, fnames in STATIONS:
        warn_lvl = float(indo.loc[gid, "Warning Level"])
        danger_lvl = float(indo.loc[gid, "Danger Level"])
        high_thresh = warn_lvl + 10.0

        file_dfs = []
        river = None
        basin = None
        for fn in fnames:
            df = pd.read_csv(os.path.join(CWC_DIR, fn))
            if river is None:
                river = str(df["River"].iloc[0]).strip()
                basin = str(df["Basin"].iloc[0]).strip()
            df["ts"] = pd.to_datetime(df[TIME_COL], format="%d-%m-%Y %H:%M", errors="coerce")
            df["wl"] = pd.to_numeric(df[WL_COL], errors="coerce")
            df["date"] = df["ts"].dt.date
            med = float(df["wl"].median())
            low_thresh = med - 10.0
            df["is_valid"] = df["wl"].notna() & (df["wl"] > 0.0) & (df["wl"] >= low_thresh) & (df["wl"] <= high_thresh)
            df["source_file"] = fn
            file_dfs.append(df[["ts", "date", "wl", "is_valid", "source_file"]])

        # Combine and check boundary duplicates if multiple files
        raw_all = pd.concat(file_dfs, ignore_index=True).sort_values("ts")
        if len(fnames) > 1:
            # Verify no date appears in multiple files; if it did, keep file with more obs
            date_file_counts = raw_all.groupby("date")["source_file"].nunique()
            dup_dates = date_file_counts[date_file_counts > 1]
            if len(dup_dates) > 0:
                print(f"WARNING: {station} has {len(dup_dates)} overlapping dates across files; keeping file with more obs.")
                keep_rows = []
                for d, grp in raw_all.groupby("date"):
                    if grp["source_file"].nunique() > 1:
                        best_f = grp.groupby("source_file")["is_valid"].sum().idxmax()
                        keep_rows.append(grp[grp["source_file"] == best_f])
                    else:
                        keep_rows.append(grp)
                raw_all = pd.concat(keep_rows, ignore_index=True)

        # Count exclusions per date
        excl_counts = raw_all.groupby("date")["is_valid"].apply(lambda s: int((~s).sum())).rename("anomaly_rows_excluded")

        valid_only = raw_all[raw_all["is_valid"]].copy()
        agg = valid_only.groupby("date", as_index=False).agg(
            daily_max_wl_m=("wl", "max"),
            daily_mean_wl_m=("wl", "mean"),
            daily_min_wl_m=("wl", "min"),
            obs_count=("wl", "count"),
        )
        agg = agg.merge(excl_counts, on="date", how="left")
        agg["station_label"] = station
        agg["gauge_num"] = gnum
        agg["river"] = river
        agg["basin"] = basin
        agg["obs_expected"] = 24
        agg["coverage_pct"] = (100.0 * agg["obs_count"] / 24.0).round(2)
        agg["daily_max_wl_m"] = agg["daily_max_wl_m"].round(3)
        agg["daily_mean_wl_m"] = agg["daily_mean_wl_m"].round(3)
        agg["daily_min_wl_m"] = agg["daily_min_wl_m"].round(3)
        agg["policy_pass_12obs"] = agg["obs_count"] >= 12
        agg["policy_pass_1obs"] = agg["obs_count"] >= 1
        agg["warning_level_m"] = warn_lvl
        agg["danger_level_m"] = danger_lvl
        agg["above_warning"] = agg["daily_max_wl_m"] > warn_lvl
        agg["above_danger"] = agg["daily_max_wl_m"] > danger_lvl

        all_daily.append(agg)

    out_df = pd.concat(all_daily, ignore_index=True)
    cols = [
        "date", "station_label", "gauge_num", "river", "basin",
        "daily_max_wl_m", "daily_mean_wl_m", "daily_min_wl_m",
        "obs_count", "obs_expected", "coverage_pct",
        "policy_pass_12obs", "policy_pass_1obs", "anomaly_rows_excluded",
        "warning_level_m", "danger_level_m", "above_warning", "above_danger",
    ]
    out_df = out_df[cols].sort_values(["station_label", "date"]).reset_index(drop=True)
    out_df.to_csv(OUT_CSV, index=False)
    print(f"Wrote {len(out_df)} daily records to {OUT_CSV}")
    print(out_df.groupby("station_label").agg(
        total_days=("date", "count"),
        pass_12obs=("policy_pass_12obs", "sum"),
        above_warn_12obs=("above_warning", lambda s: int((s & out_df.loc[s.index, "policy_pass_12obs"]).sum())),
        above_danger_12obs=("above_danger", lambda s: int((s & out_df.loc[s.index, "policy_pass_12obs"]).sum())),
    ).to_string())

if __name__ == "__main__":
    main()
