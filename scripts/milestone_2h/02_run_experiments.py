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

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
IN_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2g_regression_pairs_with_rainfall.csv")
OUT_DIR = os.path.join(BASE_DIR, "reports", "milestone_2h")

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

def compute_metrics(y_true, y_pred, pers_mae=None):
    n = len(y_true)
    if n == 0:
        return {"n_obs": 0, "mae_m": np.nan, "rmse_m": np.nan, "nse": np.nan, "skill_score_mae": np.nan}
    err = y_pred - y_true
    mae = float(np.mean(np.abs(err)))
    rmse = float(np.sqrt(np.mean(err ** 2)))
    ss_res = float(np.sum((y_true - y_pred) ** 2))
    ss_tot = float(np.sum((y_true - np.mean(y_true)) ** 2))
    nse = float(1.0 - ss_res / ss_tot) if (n >= 2 and ss_tot > 1e-12) else np.nan
    ss_mae = float(1.0 - mae / pers_mae) if (pers_mae is not None and pers_mae > 1e-12) else np.nan
    return {
        "n_obs": n,
        "mae_m": round(mae, 4),
        "rmse_m": round(rmse, 4),
        "nse": round(nse, 4) if not math.isnan(nse) else np.nan,
        "skill_score_mae": round(ss_mae, 4) if not math.isnan(ss_mae) else np.nan,
    }

def build_ridge(num_cols, use_cat=True):
    transformers = [
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num_cols),
    ]
    if use_cat:
        transformers.append(("cat", OneHotEncoder(handle_unknown="ignore"), ["station_label"]))
    return Pipeline([
        ("prep", ColumnTransformer(transformers)),
        ("model", Ridge(alpha=10.0, random_state=SEED)),
    ])

def build_rf(num_cols, use_cat=True):
    transformers = [
        ("num", SimpleImputer(strategy="median"), num_cols),
    ]
    if use_cat:
        transformers.append(("cat", OneHotEncoder(handle_unknown="ignore"), ["station_label"]))
    return Pipeline([
        ("prep", ColumnTransformer(transformers)),
        ("model", RandomForestRegressor(
            n_estimators=200, max_depth=8, min_samples_leaf=5, min_samples_split=10,
            random_state=SEED, n_jobs=-1,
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

    all_results = []
    for strat, fold_name, tr, te, is_pooled in folds:
        y_tr = tr["target_D1_exceedance"].to_numpy(dtype=float)
        y_te = te["target_D1_exceedance"].to_numpy(dtype=float)
        p_te = te["wl_exceedance_D"].to_numpy(dtype=float)

        # Evaluate Persistence + Ridge + RF across 3 feature sets
        preds_dict = {("Persistence", "BASELINE"): p_te}
        for fset_name, num_cols in FEATURE_SETS.items():
            ridge = build_ridge(num_cols, use_cat=is_pooled)
            ridge.fit(tr[num_cols + (["station_label"] if is_pooled else [])], y_tr)
            preds_dict[("Ridge", fset_name)] = ridge.predict(te[num_cols + (["station_label"] if is_pooled else [])])

            rf = build_rf(num_cols, use_cat=is_pooled)
            rf.fit(tr[num_cols + (["station_label"] if is_pooled else [])], y_tr)
            preds_dict[("RandomForest", fset_name)] = rf.predict(te[num_cols + (["station_label"] if is_pooled else [])])

        # Compute metrics per subset & per station
        stations_to_eval = ["POOLED_PRIMARY", "Anandpur", "Jamsholaghat", "Jenapur", "Jamshedpur"] if is_pooled else ["Anandpur"]
        for subset_name, mask_fn in [
            ("ALL", lambda d: np.ones(len(d), dtype=bool)),
            ("MONSOON", lambda d: (d["monsoon_flag"] == 1).to_numpy()),
            ("HIGH_WATER", lambda d: (d["above_warning_D"] == True).to_numpy()),
        ]:
            sub_mask = mask_fn(te)
            for st in stations_to_eval:
                st_mask = sub_mask if st == "POOLED_PRIMARY" else (sub_mask & (te["station_label"] == st).to_numpy())
                if st_mask.sum() == 0:
                    continue
                yt = y_te[st_mask]
                pt = p_te[st_mask]
                pers_m = compute_metrics(yt, pt, pers_mae=None)
                pers_mae_val = pers_m["mae_m"]

                for (mname, fset), yhat_full in preds_dict.items():
                    yp = yhat_full[st_mask]
                    met = compute_metrics(yt, yp, pers_mae=pers_mae_val)
                    if mname == "Persistence":
                        met["skill_score_mae"] = 0.0
                    all_results.append({
                        "strategy": strat,
                        "fold": fold_name,
                        "station_label": st,
                        "subset": subset_name,
                        "model": mname,
                        "feature_set": fset,
                        **met,
                    })

    res_df = pd.DataFrame(all_results)

    # Save specialized deliverables
    res_df[res_df["model"] == "Persistence"].to_csv(os.path.join(OUT_DIR, "milestone_2h_persistence_results.csv"), index=False)
    res_df[res_df["model"] == "Ridge"].to_csv(os.path.join(OUT_DIR, "milestone_2h_ridge_results.csv"), index=False)
    res_df[res_df["model"] == "RandomForest"].to_csv(os.path.join(OUT_DIR, "milestone_2h_random_forest_results.csv"), index=False)

    # Ablation comparison table (ALL observations, NO_RAIN vs WITH_RAIN_COMPACT vs WITH_RAIN_ALL9)
    abl = res_df[(res_df["subset"] == "ALL")].copy()
    abl.to_csv(os.path.join(OUT_DIR, "milestone_2h_rainfall_ablation_results.csv"), index=False)

    res_df[res_df["subset"] == "ALL"].to_csv(os.path.join(OUT_DIR, "milestone_2h_station_metrics.csv"), index=False)
    res_df[res_df["subset"] == "HIGH_WATER"].to_csv(os.path.join(OUT_DIR, "milestone_2h_high_water_metrics.csv"), index=False)
    res_df[res_df["subset"] == "MONSOON"].to_csv(os.path.join(OUT_DIR, "milestone_2h_monsoon_metrics.csv"), index=False)

    print("=== POOLED PRIMARY (STRATEGY C) & ANANDPUR (STRATEGY E) — ALL OBS ===")
    head = res_df[(res_df["station_label"].isin(["POOLED_PRIMARY", "Anandpur"])) & (res_df["subset"] == "ALL") & (res_df["feature_set"].isin(["BASELINE", "NO_RAIN", "WITH_RAIN_COMPACT"]))]
    print(head[head["station_label"] == "POOLED_PRIMARY"][["fold", "model", "feature_set", "n_obs", "mae_m", "rmse_m", "nse", "skill_score_mae"]].to_string(index=False))
    print("\n=== STRATEGY E (ANANDPUR EXPLORATORY) ===")
    print(head[head["strategy"] == "Strategy_E_Exploratory"][["fold", "model", "feature_set", "n_obs", "mae_m", "rmse_m", "nse", "skill_score_mae"]].to_string(index=False))

if __name__ == "__main__":
    main()
