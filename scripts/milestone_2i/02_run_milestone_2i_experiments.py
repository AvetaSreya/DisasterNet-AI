import os
import math
import datetime
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.metrics import balanced_accuracy_score

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
IN_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2g_regression_pairs_with_rainfall.csv")
OUT_DIR = os.path.join(BASE_DIR, "reports", "milestone_2i")

SEED = 42

BASE_NUM = ["wl_exceedance_D", "wl_exceedance_D_m1", "D_to_D1_change", "monsoon_flag", "sin_doy", "cos_doy"]
RAIN_COMPACT = ["rainfall_lag_1", "rainfall_lag_2", "rainfall_lag_3", "rainfall_sum_7d"]
RAIN_ALL9 = [
    "rainfall_lag_1", "rainfall_lag_2", "rainfall_lag_3", "rainfall_lag_7",
    "rainfall_sum_3d", "rainfall_sum_7d", "rainfall_mean_3d", "rainfall_mean_7d", "rainfall_max_7d",
]

FEATURE_SETS = {
    "NO_RAIN": BASE_NUM,
    "WITH_RAIN_COMPACT": BASE_NUM + RAIN_COMPACT,
    "WITH_RAIN_ALL9_EXPLORATORY": BASE_NUM + RAIN_ALL9,
}

def reg_metrics(y_wl_true, y_wl_pred, d_wl_true, d_wl_pred, pers_mae=None):
    n = len(y_wl_true)
    if n == 0:
        return {"n_obs": 0, "mae_m": np.nan, "rmse_m": np.nan, "nse_wl": np.nan, "nse_delta": np.nan, "skill_score_mae": np.nan}
    err = y_wl_pred - y_wl_true
    mae = float(np.mean(np.abs(err)))
    rmse = float(np.sqrt(np.mean(err ** 2)))

    ss_res_wl = float(np.sum((y_wl_true - y_wl_pred) ** 2))
    ss_tot_wl = float(np.sum((y_wl_true - np.mean(y_wl_true)) ** 2))
    nse_wl = float(1.0 - ss_res_wl / ss_tot_wl) if (n >= 2 and ss_tot_wl > 1e-12) else np.nan

    ss_res_d = float(np.sum((d_wl_true - d_wl_pred) ** 2))
    ss_tot_d = float(np.sum((d_wl_true - np.mean(d_wl_true)) ** 2))
    nse_d = float(1.0 - ss_res_d / ss_tot_d) if (n >= 2 and ss_tot_d > 1e-12) else np.nan

    ss_mae = float(1.0 - mae / pers_mae) if (pers_mae is not None and pers_mae > 1e-12) else np.nan
    return {
        "n_obs": n,
        "mae_m": round(mae, 4),
        "rmse_m": round(rmse, 4),
        "nse_wl": round(nse_wl, 4) if not math.isnan(nse_wl) else np.nan,
        "nse_delta": round(nse_d, 4) if not math.isnan(nse_d) else np.nan,
        "skill_score_mae": round(ss_mae, 4) if not math.isnan(ss_mae) else np.nan,
    }

def clf_metrics(y_true_bin, y_pred_bin, train_pos):
    n_pos = int(y_true_bin.sum())
    n_neg = int(len(y_true_bin) - n_pos)
    tp = int(((y_true_bin == 1) & (y_pred_bin == 1)).sum())
    fp = int(((y_true_bin == 0) & (y_pred_bin == 1)).sum())
    fn = int(((y_true_bin == 1) & (y_pred_bin == 0)).sum())
    tn = int(((y_true_bin == 0) & (y_pred_bin == 0)).sum())
    prec = round(tp / (tp + fp), 4) if (tp + fp) > 0 else np.nan
    rec = round(tp / (tp + fn), 4) if (tp + fn) > 0 else np.nan
    f1 = round(2 * tp / (2 * tp + fp + fn), 4) if (2 * tp + fp + fn) > 0 else np.nan
    bal_acc = round(float(balanced_accuracy_score(y_true_bin, y_pred_bin)), 4) if (n_pos > 0 and n_neg > 0) else np.nan
    return {
        "n_obs": len(y_true_bin),
        "train_pos": int(train_pos),
        "n_pos": n_pos,
        "n_neg": n_neg,
        "tp": tp, "fp": fp, "fn": fn, "tn": tn,
        "precision": prec,
        "recall": rec,
        "f1": f1,
        "balanced_accuracy": bal_acc,
        "unstable_warning": n_pos < 10,
    }

def build_ridge(num_cols, use_cat=True):
    trf = [("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num_cols)]
    if use_cat:
        trf.append(("cat", OneHotEncoder(handle_unknown="ignore"), ["station_label"]))
    return Pipeline([("prep", ColumnTransformer(trf)), ("model", Ridge(alpha=10.0, random_state=SEED))])

def build_rf(num_cols, criterion, use_cat=True):
    trf = [("num", SimpleImputer(strategy="median"), num_cols)]
    if use_cat:
        trf.append(("cat", OneHotEncoder(handle_unknown="ignore"), ["station_label"]))
    return Pipeline([
        ("prep", ColumnTransformer(trf)),
        ("model", RandomForestRegressor(
            criterion=criterion, n_estimators=200, max_depth=8,
            min_samples_leaf=5, min_samples_split=10, random_state=SEED, n_jobs=-1,
        )),
    ])

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    df = pd.read_csv(IN_CSV)
    df["d_obj"] = pd.to_datetime(df["date_D"]).dt.date
    df["year"] = pd.to_datetime(df["date_D"]).dt.year
    df["wl_exceedance_D_m1"] = df["D_minus1_max_wl"] - df["warning_level_m"]
    df["sin_doy"] = np.sin(2.0 * np.pi * df["day_of_year"] / 366.0)
    df["cos_doy"] = np.cos(2.0 * np.pi * df["day_of_year"] / 366.0)
    df["delta_WL"] = df["target_D1_max_wl"] - df["D_max_wl"]

    prim20 = df[(df["include_primary"] == True) & (df["year"] <= 2020)].copy()
    an = df[df["station_label"] == "Anandpur"].copy()

    folds = [
        ("Strategy_C", "Fold_1_2019Q4", prim20[prim20["d_obj"] <= datetime.date(2019, 8, 31)],
         prim20[(prim20["d_obj"] >= datetime.date(2019, 9, 4)) & (prim20["d_obj"] <= datetime.date(2019, 12, 31))], True),
        ("Strategy_C", "Fold_2_2020H1", prim20[prim20["d_obj"] <= datetime.date(2019, 12, 31)],
         prim20[(prim20["d_obj"] >= datetime.date(2020, 1, 4)) & (prim20["d_obj"] <= datetime.date(2020, 6, 30))], True),
        ("Strategy_C", "Fold_3_2020H2", prim20[prim20["d_obj"] <= datetime.date(2020, 6, 30)],
         prim20[(prim20["d_obj"] >= datetime.date(2020, 7, 4)) & (prim20["d_obj"] <= datetime.date(2020, 12, 31))], True),
        ("Strategy_E_Exploratory", "Anandpur_Val_2022_2023", an[an["d_obj"] <= datetime.date(2021, 12, 31)],
         an[(an["d_obj"] >= datetime.date(2022, 1, 4)) & (an["d_obj"] <= datetime.date(2023, 12, 31))], False),
        ("Strategy_E_Exploratory", "Anandpur_Test_2024_2025", an[an["d_obj"] <= datetime.date(2023, 12, 31)],
         an[(an["d_obj"] >= datetime.date(2024, 1, 4)) & (an["d_obj"] <= datetime.date(2025, 12, 31))], False),
    ]

    reg_rows = []
    d2_clf_rows = []

    for strat, fold_name, tr, te, is_pooled in folds:
        d_tr = tr["delta_WL"].to_numpy(dtype=float)
        d_te = te["delta_WL"].to_numpy(dtype=float)
        wl_d_te = te["D_max_wl"].to_numpy(dtype=float)
        wl_t_te = te["target_D1_max_wl"].to_numpy(dtype=float)
        warn_te = te["warning_level_m"].to_numpy(dtype=float)

        # Predictions in delta_WL space
        delta_preds = {("Persistence_ZeroDelta", "BASELINE"): np.zeros(len(te), dtype=float)}
        for fset_name, num_cols in FEATURE_SETS.items():
            cols = num_cols + (["station_label"] if is_pooled else [])
            ridge = build_ridge(num_cols, use_cat=is_pooled)
            ridge.fit(tr[cols], d_tr)
            delta_preds[("Residual_Ridge", fset_name)] = ridge.predict(te[cols])

            rf_mse = build_rf(num_cols, "squared_error", use_cat=is_pooled)
            rf_mse.fit(tr[cols], d_tr)
            delta_preds[("Residual_RF_MSE", fset_name)] = rf_mse.predict(te[cols])

            rf_mae = build_rf(num_cols, "absolute_error", use_cat=is_pooled)
            rf_mae.fit(tr[cols], d_tr)
            delta_preds[("Residual_RF_MAE", fset_name)] = rf_mae.predict(te[cols])

        stations = ["POOLED_PRIMARY", "Anandpur", "Jamsholaghat", "Jenapur", "Jamshedpur"] if is_pooled else ["Anandpur"]
        subsets = [
            ("ALL", lambda d: np.ones(len(d), dtype=bool)),
            ("MONSOON", lambda d: (d["monsoon_flag"] == 1).to_numpy()),
            ("D1_HIGH_WATER_CONT", lambda d: (d["D_max_wl"] > d["warning_level_m"]).to_numpy()),
            ("D2_NEXT_DAY_EXCEED", lambda d: (d["target_D1_max_wl"] > d["warning_level_m"]).to_numpy()),
        ]

        for sub_name, mask_fn in subsets:
            sm = mask_fn(te)
            for st in stations:
                m = sm if st == "POOLED_PRIMARY" else (sm & (te["station_label"] == st).to_numpy())
                if m.sum() == 0:
                    continue
                yt_wl = wl_t_te[m]
                yt_d = d_te[m]
                pers_wl = wl_d_te[m]
                pers_d = np.zeros(int(m.sum()), dtype=float)
                pers_mae_val = reg_metrics(yt_wl, pers_wl, yt_d, pers_d)["mae_m"]

                for (mname, fset), dp_full in delta_preds.items():
                    dp = dp_full[m]
                    yp_wl = wl_d_te[m] + dp
                    met = reg_metrics(yt_wl, yp_wl, yt_d, dp, pers_mae=pers_mae_val)
                    if mname == "Persistence_ZeroDelta":
                        met["skill_score_mae"] = 0.0
                    reg_rows.append({
                        "strategy": strat, "fold": fold_name, "station_label": st,
                        "subset": sub_name, "model": mname, "feature_set": fset, **met,
                    })

        # D2 Binary Classification (POOLED_PRIMARY and per-station)
        y_true_bin_all = (wl_t_te > warn_te).astype(int)
        for st in stations:
            m = np.ones(len(te), dtype=bool) if st == "POOLED_PRIMARY" else (te["station_label"] == st).to_numpy()
            if m.sum() == 0:
                continue
            tr_sub = tr if st == "POOLED_PRIMARY" else tr[tr["station_label"] == st]
            tr_pos = int((tr_sub["target_D1_max_wl"] > tr_sub["warning_level_m"]).sum())
            yb_true = y_true_bin_all[m]
            for (mname, fset), dp_full in delta_preds.items():
                yp_wl = wl_d_te[m] + dp_full[m]
                yb_pred = (yp_wl > warn_te[m]).astype(int)
                cmet = clf_metrics(yb_true, yb_pred, tr_pos)
                d2_clf_rows.append({
                    "strategy": strat, "fold": fold_name, "station_label": st,
                    "model": mname, "feature_set": fset, **cmet,
                })

    res_df = pd.DataFrame(reg_rows)
    clf_df = pd.DataFrame(d2_clf_rows)

    # Save all required Milestone 2I CSV deliverables
    res_df[res_df["subset"] == "ALL"].to_csv(os.path.join(OUT_DIR, "milestone_2i_residual_model_comparison.csv"), index=False)
    res_df[(res_df["subset"] == "ALL") & (res_df["model"].isin(["Persistence_ZeroDelta", "Residual_RF_MSE", "Residual_RF_MAE"]))].to_csv(
        os.path.join(OUT_DIR, "milestone_2i_mae_model_comparison.csv"), index=False
    )
    res_df[res_df["subset"] == "ALL"].to_csv(os.path.join(OUT_DIR, "milestone_2i_rainfall_ablation.csv"), index=False)
    res_df[res_df["subset"] == "D1_HIGH_WATER_CONT"].to_csv(os.path.join(OUT_DIR, "milestone_2i_high_water_continuation_metrics.csv"), index=False)
    clf_df.to_csv(os.path.join(OUT_DIR, "milestone_2i_next_day_warning_exceedance_metrics.csv"), index=False)
    res_df[res_df["station_label"] != "POOLED_PRIMARY"].to_csv(os.path.join(OUT_DIR, "milestone_2i_station_level_metrics.csv"), index=False)
    res_df[res_df["subset"] == "MONSOON"].to_csv(os.path.join(OUT_DIR, "milestone_2i_monsoon_metrics.csv"), index=False)

    print("=== POOLED PRIMARY (ALL OBS) — RESIDUAL & MAE COMPARISON ===")
    sub_print = res_df[(res_df["station_label"] == "POOLED_PRIMARY") & (res_df["subset"] == "ALL") & (res_df["feature_set"].isin(["BASELINE", "NO_RAIN", "WITH_RAIN_COMPACT"]))]
    print(sub_print[["fold", "model", "feature_set", "n_obs", "mae_m", "rmse_m", "nse_wl", "nse_delta", "skill_score_mae"]].to_string(index=False))

    print("\n=== STRATEGY E (ANANDPUR ALL OBS) ===")
    sub_e = res_df[(res_df["strategy"] == "Strategy_E_Exploratory") & (res_df["subset"] == "ALL") & (res_df["feature_set"].isin(["BASELINE", "NO_RAIN", "WITH_RAIN_COMPACT"]))]
    print(sub_e[["fold", "model", "feature_set", "n_obs", "mae_m", "rmse_m", "nse_wl", "nse_delta", "skill_score_mae"]].to_string(index=False))

    print("\n=== D2 NEXT-DAY WARNING EXCEEDANCE CLASSIFICATION (POOLED_PRIMARY) ===")
    cprint = clf_df[(clf_df["station_label"] == "POOLED_PRIMARY") & (clf_df["feature_set"].isin(["BASELINE", "NO_RAIN", "WITH_RAIN_COMPACT"]))]
    print(cprint[["fold", "model", "feature_set", "n_pos", "tp", "fp", "fn", "precision", "recall", "f1"]].to_string(index=False))

if __name__ == "__main__":
    main()
