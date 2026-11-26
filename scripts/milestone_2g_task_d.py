import os
import datetime
import numpy as np
import pandas as pd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
PAIRS_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_regression_pairs.csv")
DAILY_RAIN_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2g_daily_catchment_rainfall.csv")
OUT_FEAT_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2g_rainfall_features.csv")

def main():
    pairs = pd.read_csv(PAIRS_CSV)
    rain = pd.read_csv(DAILY_RAIN_CSV)

    # Build fast lookup: (station_label, date_str) -> row dict
    rain_map = {}
    for _, r in rain.iterrows():
        rain_map[(r["station_label"], r["date"])] = (
            r["catchment_rain_mm"],
            r["nearest_cell_rain_mm"],
            float(r["valid_area_pct"]),
            bool(r["pass_95pct"]),
            bool(r["pass_90pct"]),
            bool(r["pass_80pct"]),
        )

    feat_rows = []
    for _, pr in pairs.iterrows():
        st = pr["station_label"]
        d_str = pr["date_D"]
        d_obj = datetime.date.fromisoformat(d_str)

        lags = []
        near_lags = []
        cov_pcts = []
        pass95 = []
        pass90 = []
        pass80 = []

        for k in range(1, 8):
            kd = (d_obj - datetime.timedelta(days=k)).isoformat()
            rec = rain_map.get((st, kd))
            if rec is None or pd.isna(rec[0]) or not rec[3]:
                lags.append(np.nan)
                near_lags.append(np.nan if rec is None else rec[1])
                cov_pcts.append(0.0 if rec is None else rec[2])
                pass95.append(False)
                pass90.append(False if rec is None else rec[4])
                pass80.append(False if rec is None else rec[5])
            else:
                lags.append(float(rec[0]))
                near_lags.append(float(rec[1]))
                cov_pcts.append(float(rec[2]))
                pass95.append(True)
                pass90.append(bool(rec[4]))
                pass80.append(bool(rec[5]))

        w3_ok = all(pass95[:3]) and all(not np.isnan(x) for x in lags[:3])
        w7_ok = all(pass95) and all(not np.isnan(x) for x in lags)

        feat_rows.append({
            "station_label": st,
            "date_D": d_str,
            "rainfall_lag_1": round(lags[0], 4) if not np.isnan(lags[0]) else np.nan,
            "rainfall_lag_2": round(lags[1], 4) if not np.isnan(lags[1]) else np.nan,
            "rainfall_lag_3": round(lags[2], 4) if not np.isnan(lags[2]) else np.nan,
            "rainfall_lag_7": round(lags[6], 4) if not np.isnan(lags[6]) else np.nan,
            "rainfall_sum_3d": round(sum(lags[:3]), 4) if w3_ok else np.nan,
            "rainfall_sum_7d": round(sum(lags), 4) if w7_ok else np.nan,
            "rainfall_mean_3d": round(sum(lags[:3]) / 3.0, 4) if w3_ok else np.nan,
            "rainfall_mean_7d": round(sum(lags) / 7.0, 4) if w7_ok else np.nan,
            "rainfall_max_7d": round(max(lags), 4) if w7_ok else np.nan,
            "nearest_cell_lag_1": round(near_lags[0], 4) if not np.isnan(near_lags[0]) else np.nan,
            "nearest_cell_sum_7d": round(sum(near_lags), 4) if (w7_ok and all(not np.isnan(x) for x in near_lags)) else np.nan,
            "rainfall_lag1_valid": bool(pass95[0] and not np.isnan(lags[0])),
            "rainfall_3d_complete": bool(w3_ok),
            "rainfall_7d_complete": bool(w7_ok),
            "rainfall_7d_complete_90pct": bool(all(pass90)),
            "rainfall_7d_complete_80pct": bool(all(pass80)),
            "rainfall_7d_min_valid_area_pct": round(min(cov_pcts), 3),
            "rainfall_temporal_status": "CONSERVATIVE_RESEARCH_APPROX_D_MINUS_1",
        })

    out_df = pd.DataFrame(feat_rows)
    out_df.to_csv(OUT_FEAT_CSV, index=False)
    print(f"Wrote {len(out_df)} feature rows to {OUT_FEAT_CSV}")
    print("Complete lag_1:", int(out_df["rainfall_lag1_valid"].sum()),
          "| Complete 3d:", int(out_df["rainfall_3d_complete"].sum()),
          "| Complete 7d:", int(out_df["rainfall_7d_complete"].sum()))

if __name__ == "__main__":
    main()
