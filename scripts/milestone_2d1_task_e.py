import os
import datetime
import numpy as np
import pandas as pd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
IN_DAILY = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_daily_max_water_level.csv")
OUT_PAIRS = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_regression_pairs.csv")

PRIMARY_STATIONS = {"Anandpur", "Jamsholaghat", "Jenapur", "Jamshedpur"}
SINGLE_FILE_MAP = {
    "Jamsholaghat": "cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv",
    "Jenapur": "cwc_wl_jenapur_1991_2020.csv",
    "Jamshedpur": "cwc_wl_jamshedpur_subarnarekha_1991_2020.csv",
    "Akhuapada": "cwc_wl_akhuapada_1991_2020.csv",
    "Rajghat": "cwc_wl_rajghat_subarnarekha_1991_2020.csv",
}

def main():
    df = pd.read_csv(IN_DAILY)
    df["date_obj"] = pd.to_datetime(df["date"]).dt.date

    pair_rows = []
    stats_rows = []

    for station, grp in df.groupby("station_label", sort=False):
        total_qc_days = len(grp)
        passing = grp[grp["policy_pass_12obs"]].sort_values("date_obj").copy()
        n_pass = len(passing)
        n_cov_excl = total_qc_days - n_pass

        wl_map = dict(zip(passing["date_obj"], passing["daily_max_wl_m"]))
        warn_lvl = float(passing["warning_level_m"].iloc[0])
        danger_lvl = float(passing["danger_level_m"].iloc[0])
        gnum = str(passing["gauge_num"].iloc[0])
        river = str(passing["river"].iloc[0])
        basin = str(passing["basin"].iloc[0])
        is_primary = station in PRIMARY_STATIONS

        n_pairs = 0
        n_no_next_day = 0
        n_full_lags = 0

        for d in sorted(wl_map.keys()):
            d1 = d + datetime.timedelta(days=1)
            if d1 not in wl_map:
                n_no_next_day += 1
                continue

            n_pairs += 1
            d_m1 = d - datetime.timedelta(days=1)
            d_m2 = d - datetime.timedelta(days=2)
            d_m3 = d - datetime.timedelta(days=3)

            w0 = wl_map[d]
            wm1 = wl_map.get(d_m1, np.nan)
            wm2 = wl_map.get(d_m2, np.nan)
            wm3 = wl_map.get(d_m3, np.nan)

            if not (np.isnan(wm1) or np.isnan(wm2) or np.isnan(wm3)):
                n_full_lags += 1

            chg_01 = round(w0 - wm1, 3) if not np.isnan(wm1) else np.nan
            chg_12 = round(wm1 - wm2, 3) if not (np.isnan(wm1) or np.isnan(wm2)) else np.nan

            if station == "Anandpur":
                if d1 <= datetime.date(2020, 12, 31):
                    src = "cwc_wl_anandpur_baitarani_1991_2020.csv"
                elif d >= datetime.date(2021, 1, 1):
                    src = "cwc_wl_anandpur_baitarani_2021_2025.csv"
                else:
                    src = "cwc_wl_anandpur_baitarani_1991_2020.csv; cwc_wl_anandpur_baitarani_2021_2025.csv"
            else:
                src = SINGLE_FILE_MAP[station]

            pair_rows.append({
                "station_label": station,
                "gauge_num": gnum,
                "river": river,
                "basin": basin,
                "include_primary": is_primary,
                "date_D": d.isoformat(),
                "date_D1": d1.isoformat(),
                "D_max_wl": w0,
                "D_minus1_max_wl": wm1,
                "D_minus2_max_wl": wm2,
                "D_minus3_max_wl": wm3,
                "D_to_D1_change": chg_01,
                "D1_to_D2_change": chg_12,
                "target_D1_max_wl": wl_map[d1],
                "warning_level_m": warn_lvl,
                "danger_level_m": danger_lvl,
                "wl_exceedance_D": round(w0 - warn_lvl, 3),
                "target_D1_exceedance": round(wl_map[d1] - warn_lvl, 3),
                "monsoon_flag": 1 if d.month in (6, 7, 8, 9) else 0,
                "day_of_year": d.timetuple().tm_yday,
                "above_warning_D": bool(w0 > warn_lvl),
                "source_files": src,
            })

        stats_rows.append({
            "station_label": station,
            "include_primary": is_primary,
            "qc_valid_days": total_qc_days,
            "cov_excl_days": n_cov_excl,
            "passing_12obs_days": n_pass,
            "no_next_day_excl": n_no_next_day,
            "valid_pairs": n_pairs,
            "full_3day_lag_pairs": n_full_lags,
        })

    out_df = pd.DataFrame(pair_rows).sort_values(["station_label", "date_D"]).reset_index(drop=True)
    out_df.to_csv(OUT_PAIRS, index=False)
    print(f"Wrote {len(out_df)} pairs to {OUT_PAIRS}")
    print(pd.DataFrame(stats_rows).to_string(index=False))

if __name__ == "__main__":
    main()
