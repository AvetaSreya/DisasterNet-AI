import os
import math
import numpy as np
import pandas as pd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
IN_PAIRS = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_regression_pairs.csv")
OUT_CSV = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2d_1_persistence_baseline.csv")

def eval_persistence(sub, target_col="target_D1_max_wl", pred_col="D_max_wl"):
    n = len(sub)
    if n == 0:
        return None
    y = sub[target_col].to_numpy(dtype=float)
    yhat = sub[pred_col].to_numpy(dtype=float)
    err = yhat - y
    mae = float(np.mean(np.abs(err)))
    rmse = float(np.sqrt(np.mean(err ** 2)))
    ss_res = float(np.sum((y - yhat) ** 2))
    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    nse = float(1.0 - ss_res / ss_tot) if ss_tot > 0 else float("nan")
    r2 = float(np.corrcoef(y, yhat)[0, 1] ** 2) if (n > 1 and np.std(y) > 0 and np.std(yhat) > 0) else float("nan")

    hw = sub[sub["above_warning_D"] == True]
    n_hw = len(hw)
    if n_hw > 0:
        hw_err = hw[pred_col].to_numpy(dtype=float) - hw[target_col].to_numpy(dtype=float)
        mae_hw = float(np.mean(np.abs(hw_err)))
        rmse_hw = float(np.sqrt(np.mean(hw_err ** 2)))
    else:
        mae_hw = float("nan")
        rmse_hw = float("nan")

    return {
        "n_pairs": n,
        "mae_m": round(mae, 4),
        "rmse_m": round(rmse, 4),
        "r2": round(r2, 4) if not math.isnan(r2) else np.nan,
        "nse": round(nse, 4) if not math.isnan(nse) else np.nan,
        "mean_target_wl_m": round(float(np.mean(y)), 4),
        "mean_error_m": round(float(np.mean(err)), 4),
        "n_highwater_pairs": n_hw,
        "mae_highwater_m": round(mae_hw, 4) if not math.isnan(mae_hw) else np.nan,
        "rmse_highwater_m": round(rmse_hw, 4) if not math.isnan(rmse_hw) else np.nan,
    }

def main():
    df = pd.read_csv(IN_PAIRS)
    df["year_D"] = pd.to_datetime(df["date_D"]).dt.year

    rows = []
    stations = ["Anandpur", "Jamsholaghat", "Jenapur", "Jamshedpur", "Akhuapada", "Rajghat"]

    for split_name, sub_all in [("full_dataset", df), ("test_2020", df[df["year_D"] == 2020])]:
        for st in stations:
            st_df = sub_all[sub_all["station_label"] == st]
            m = eval_persistence(st_df)
            if m is not None:
                m["station_label"] = st
                m["split"] = split_name
                rows.append(m)

        prim = sub_all[sub_all["include_primary"] == True]
        m_raw = eval_persistence(prim, "target_D1_max_wl", "D_max_wl")
        if m_raw is not None:
            m_raw["station_label"] = "Pooled_Primary_RawWL"
            m_raw["split"] = split_name
            rows.append(m_raw)

        m_exc = eval_persistence(prim, "target_D1_exceedance", "wl_exceedance_D")
        if m_exc is not None:
            m_exc["station_label"] = "Pooled_Primary_Exceedance"
            m_exc["split"] = split_name
            rows.append(m_exc)

    cols = [
        "station_label", "split", "n_pairs", "mae_m", "rmse_m", "r2", "nse",
        "mean_target_wl_m", "mean_error_m", "n_highwater_pairs", "mae_highwater_m", "rmse_highwater_m",
    ]
    out_df = pd.DataFrame(rows)[cols]
    out_df.to_csv(OUT_CSV, index=False)
    print(out_df.to_string(index=False))

if __name__ == "__main__":
    main()
