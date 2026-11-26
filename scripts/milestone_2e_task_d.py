import os
import datetime
import pandas as pd
import imdlib as imd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
PAIRS_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_regression_pairs.csv")
IMD_ROOT = r"D:\DisasterNet-AI\data\raw\imd"
OUT_CSV = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2e_rainfall_pair_coverage.csv")

def eval_scenario(df, avail_dates, scenario_name):
    rows = []
    stations = ["Anandpur", "Jamsholaghat", "Jenapur", "Jamshedpur", "Akhuapada", "Rajghat"]
    for st in stations + ["ALL_PRIMARY", "ALL_INCLUDED"]:
        if st == "ALL_PRIMARY":
            sub = df[df["include_primary"] == True]
        elif st == "ALL_INCLUDED":
            sub = df
        else:
            sub = df[df["station_label"] == st]

        n_total = len(sub)
        n_d1 = n_d2 = n_d3 = n_7d = n_complete = 0
        for d in sub["date_obj"]:
            has_1 = (d - datetime.timedelta(days=1)) in avail_dates
            has_2 = (d - datetime.timedelta(days=2)) in avail_dates
            has_3 = (d - datetime.timedelta(days=3)) in avail_dates
            has_7 = all((d - datetime.timedelta(days=k)) in avail_dates for k in range(1, 8))
            n_d1 += int(has_1)
            n_d2 += int(has_2)
            n_d3 += int(has_3)
            n_7d += int(has_7)
            n_complete += int(has_7)

        lost = n_total - n_complete
        pct_lost = round(100.0 * lost / n_total, 2) if n_total > 0 else 0.0
        rows.append({
            "scenario": scenario_name,
            "station_label": st,
            "n_cwc_pairs": n_total,
            "n_with_D_minus1": n_d1,
            "n_with_D_minus2": n_d2,
            "n_with_D_minus3": n_d3,
            "n_with_7day_D1_to_D7": n_7d,
            "n_complete_windows": n_complete,
            "pairs_lost": lost,
            "pct_pairs_lost": pct_lost,
        })
    return rows

def main():
    df = pd.read_csv(PAIRS_CSV)
    df["date_obj"] = pd.to_datetime(df["date_D"]).dt.date
    print("CWC pair years present:", sorted(pd.to_datetime(df["date_D"]).dt.year.unique().tolist()))

    # 1. Existing 2020 file dates
    ds = imd.open_data("rain", 2020, 2020, "yearwise", IMD_ROOT).get_xarray()
    dates_2020 = set(pd.to_datetime(ds["time"].values).date)

    # 2. Proposed full acquisition: 2014, 2019, 2020, 2021-2024 (archive) + 2025 (if available)
    # Build calendar dates for 2014, 2019-2025 (and also 2014..2024 without 2025 to see 2025 impact)
    def year_range_dates(years):
        s = set()
        for y in years:
            d = datetime.date(y, 1, 1)
            end = datetime.date(y, 12, 31)
            while d <= end:
                s.add(d)
                d += datetime.timedelta(days=1)
        return s

    dates_2014_2024 = year_range_dates([2014, 2019, 2020, 2021, 2022, 2023, 2024])
    dates_2014_2025 = year_range_dates([2014, 2019, 2020, 2021, 2022, 2023, 2024, 2025])

    rows = []
    rows.extend(eval_scenario(df, dates_2020, "1_existing_2020_only"))
    rows.extend(eval_scenario(df, dates_2020, "2_all_workspace_available"))
    rows.extend(eval_scenario(df, dates_2014_2024, "3a_proposed_2014_2019_2024_archive"))
    rows.extend(eval_scenario(df, dates_2014_2025, "3b_proposed_2014_2019_2025_full"))

    out_df = pd.DataFrame(rows)
    out_df.to_csv(OUT_CSV, index=False)
    print(out_df.to_string(index=False))

if __name__ == "__main__":
    main()
