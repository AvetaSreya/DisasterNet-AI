import os
import datetime
import pandas as pd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
PAIRS_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_regression_pairs.csv")
OUT_CSV = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2e_validation_strategy_comparison.csv")

def longest_seq(dates):
    s = sorted(set(dates))
    if not s:
        return 0
    best = cur = 1
    for i in range(1, len(s)):
        if (s[i] - s[i - 1]).days == 1:
            cur += 1
            best = max(best, cur)
        else:
            cur = 1
    return best

def summarize_split(name, tr, va, te, leakage_note):
    def stats(sub):
        if len(sub) == 0:
            return 0, 0, 0.0, 0, 0, 0
        years = sorted(pd.to_datetime(sub["date_D"]).dt.year.unique().tolist())
        monsoon_years = sum(1 for y in years if (sub.loc[pd.to_datetime(sub["date_D"]).dt.year == y, "monsoon_flag"].sum() >= 10))
        mon_pct = round(100.0 * sub["monsoon_flag"].mean(), 1)
        hw = int((sub["above_warning_D"] | (sub["target_D1_exceedance"] > 0)).sum())
        danger = int((sub["target_D1_max_wl"] > sub["danger_level_m"]).sum())
        lseq = max(longest_seq(pd.to_datetime(g["date_D"]).dt.date) for _, g in sub.groupby("station_label"))
        return len(sub), monsoon_years, mon_pct, hw, danger, lseq

    tr_n, tr_my, tr_mp, tr_hw, tr_dg, tr_ls = stats(tr)
    va_n, va_my, va_mp, va_hw, va_dg, va_ls = stats(va)
    te_n, te_my, te_mp, te_hw, te_dg, te_ls = stats(te)
    all_df = pd.concat([tr, va, te], ignore_index=True)

    return {
        "strategy": name,
        "n_stations": int(all_df["station_label"].nunique()),
        "train_pairs": tr_n,
        "val_pairs": va_n,
        "test_pairs": te_n,
        "train_monsoon_seasons": tr_my,
        "val_monsoon_seasons": va_my,
        "test_monsoon_seasons": te_my,
        "train_monsoon_pct": tr_mp,
        "test_monsoon_pct": te_mp,
        "train_hw_pairs": tr_hw,
        "val_hw_pairs": va_hw,
        "test_hw_pairs": te_hw,
        "train_danger_exceedances": tr_dg,
        "test_danger_exceedances": te_dg,
        "longest_seq_days": max(tr_ls, va_ls, te_ls),
        "leakage_control": leakage_note,
    }

def main():
    df = pd.read_csv(PAIRS_CSV)
    df["d_obj"] = pd.to_datetime(df["date_D"]).dt.date
    df["year"] = pd.to_datetime(df["date_D"]).dt.year
    prim = df[df["include_primary"] == True].copy()

    rows = []

    # A. Strict chronological split across all primary stations (2014-2018 / 2019 / 2020, 3-day embargo at 2020-01-01)
    tr_a = prim[prim["year"] <= 2018]
    va_a = prim[prim["year"] == 2019]
    te_a = prim[(prim["year"] == 2020) & (prim["d_obj"] >= datetime.date(2020, 1, 4))]
    rows.append(summarize_split("A_Strict_Chronological_2014_2019_2020", tr_a, va_a, te_a, "Controllable (3-day embargo at 2020-01-01; 2014-2019 separated by gap)"))

    # B. Station-specific chronological split (60/20/20 by sorted dates per station, 3-day embargo)
    tr_b_list, va_b_list, te_b_list = [], [], []
    for _, g in prim.groupby("station_label"):
        g = g.sort_values("d_obj").reset_index(drop=True)
        n = len(g)
        i1 = int(0.6 * n)
        i2 = int(0.8 * n)
        tr_b_list.append(g.iloc[:i1])
        va_b_list.append(g.iloc[i1 + 3:i2])
        te_b_list.append(g.iloc[i2 + 3:])
    rows.append(summarize_split(
        "B_Station_Specific_60_20_20",
        pd.concat(tr_b_list), pd.concat(va_b_list), pd.concat(te_b_list),
        "WARNING: Cross-station date overlap (Anandpur 2014-2021 train overlaps 2020 test of other stations)"
    ))

    # C. Rolling-origin expanding window (2014-2020 primary, 3 expanding test windows in 2019-2020; report final fold + note)
    # Fold 1: Train <=2019-08-31, Test 2019-09-04..2019-12-31
    # Fold 2: Train <=2019-12-31, Test 2020-01-04..2020-06-30
    # Fold 3: Train <=2020-06-30, Test 2020-07-04..2020-12-06
    p20 = prim[prim["year"] <= 2020]
    tr_c = p20[p20["d_obj"] <= datetime.date(2020, 6, 30)]
    va_c = p20[(p20["d_obj"] >= datetime.date(2019, 9, 4)) & (p20["d_obj"] <= datetime.date(2019, 12, 31))]
    te_c = p20[p20["d_obj"] >= datetime.date(2020, 7, 4)]
    rows.append(summarize_split(
        "C_Rolling_Origin_FinalFold_2020H2",
        tr_c, va_c, te_c,
        "Controllable with 3-day embargo per fold; captures 2019+2020H1 in training before 2020 monsoon test"
    ))

    # D. Leave-One-Station-Out (example: hold out Jenapur; Train on Anandpur+Jamsholaghat+Jamshedpur 2014-2020)
    p20 = prim[prim["year"] <= 2020]
    tr_d = p20[p20["station_label"] != "Jenapur"]
    va_d = p20.iloc[0:0]
    te_d = p20[p20["station_label"] == "Jenapur"]
    rows.append(summarize_split(
        "D_LOSO_Holdout_Jenapur_2014_2020",
        tr_d, va_d, te_d,
        "CAUTION: Shared regional storm dates in Train & Test (not temporally independent); not unseen-basin"
    ))

    # E. Exploratory single-station extended (Anandpur 2014-2025: Train 2014-2021, Val 2022-2023, Test 2024-2025)
    an = df[df["station_label"] == "Anandpur"].copy()
    tr_e = an[an["year"] <= 2021]
    va_e = an[(an["year"].isin([2022, 2023])) & (an["d_obj"] >= datetime.date(2022, 1, 4))]
    te_e = an[(an["year"].isin([2024, 2025])) & (an["d_obj"] >= datetime.date(2024, 1, 4))]
    rows.append(summarize_split(
        "E_Exploratory_Anandpur_2014_2025",
        tr_e, va_e, te_e,
        "Controllable (3-day embargo at 2022-01-01 and 2024-01-01); single-station only"
    ))

    out_df = pd.DataFrame(rows)
    out_df.to_csv(OUT_CSV, index=False)
    print(out_df[["strategy", "n_stations", "train_pairs", "val_pairs", "test_pairs", "train_monsoon_seasons", "train_hw_pairs", "test_hw_pairs", "longest_seq_days"]].to_string(index=False))

if __name__ == "__main__":
    main()
