import os
import datetime
import pandas as pd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
IN_DAILY = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_daily_max_water_level.csv")
IN_PAIRS = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_regression_pairs.csv")
OUT_MD = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2d_1_integrity_audit.md")

def main():
    daily = pd.read_csv(IN_DAILY)
    pairs = pd.read_csv(IN_PAIRS)

    checks = []

    # 1. No duplicate (station_label, date_D) pairs
    n_dups = int(pairs.duplicated(subset=["station_label", "date_D"]).sum())
    checks.append(("1_no_duplicate_pairs", n_dups == 0, f"duplicates={n_dups}"))

    # 2. No NaN in core columns
    core_cols = ["date_D", "date_D1", "target_D1_max_wl", "D_max_wl"]
    n_nan = int(pairs[core_cols].isna().sum().sum())
    checks.append(("2_no_nan_core_cols", n_nan == 0, f"nan_count={n_nan}"))

    # 3. date_D1 - date_D == 1 day for every row
    d0 = pd.to_datetime(pairs["date_D"])
    d1 = pd.to_datetime(pairs["date_D1"])
    non_consec = int(((d1 - d0).dt.days != 1).sum())
    checks.append(("3_strict_consecutive_days", non_consec == 0, f"non_consecutive_rows={non_consec}"))

    # 4. target_D1_max_wl within physically plausible range (>0, < warning + 20m)
    t_bad = int(((pairs["target_D1_max_wl"] <= 0.0) | (pairs["target_D1_max_wl"] >= pairs["warning_level_m"] + 20.0)).sum())
    checks.append(("4_target_plausible_range", t_bad == 0, f"out_of_range_rows={t_bad}"))

    # 5. D_max_wl within physically plausible range (>0, < warning + 20m)
    d_bad = int(((pairs["D_max_wl"] <= 0.0) | (pairs["D_max_wl"] >= pairs["warning_level_m"] + 20.0)).sum())
    checks.append(("5_feature_plausible_range", d_bad == 0, f"out_of_range_rows={d_bad}"))

    # 6. No Govindpur or Adityapur rows present
    bad_stations = pairs["station_label"].str.contains("Govindpur|Adityapur", case=False, na=False).sum()
    checks.append(("6_excluded_stations_absent", int(bad_stations) == 0, f"excluded_station_rows={int(bad_stations)}"))

    # 7. No rows from dates where policy_pass_12obs = False
    passing_keys = set(zip(daily.loc[daily["policy_pass_12obs"], "station_label"], daily.loc[daily["policy_pass_12obs"], "date"]))
    pair_d_keys = set(zip(pairs["station_label"], pairs["date_D"]))
    pair_d1_keys = set(zip(pairs["station_label"], pairs["date_D1"]))
    bad_cov = len(pair_d_keys - passing_keys) + len(pair_d1_keys - passing_keys)
    checks.append(("7_all_dates_pass_12obs", bad_cov == 0, f"non_passing_date_refs={bad_cov}"))

    # 8. Anandpur lag check at 2021-01-02 (D-1 must equal 2021-01-01 daily_max, not 2020-12-31)
    an_2021_01_01 = daily[(daily["station_label"] == "Anandpur") & (daily["date"] == "2021-01-01")]["daily_max_wl_m"].iloc[0]
    an_2021_01_02_pair = pairs[(pairs["station_label"] == "Anandpur") & (pairs["date_D"] == "2021-01-02")]
    lag_ok = len(an_2021_01_02_pair) == 1 and float(an_2021_01_02_pair["D_minus1_max_wl"].iloc[0]) == float(an_2021_01_01)
    checks.append(("8_anandpur_boundary_lag_exact", bool(lag_ok), f"2021-01-01={an_2021_01_01}, pair_D_minus1={float(an_2021_01_02_pair['D_minus1_max_wl'].iloc[0]) if len(an_2021_01_02_pair) else 'MISSING'}"))

    # 9. Lags do not cross station boundaries (verify every non-NaN D-1 matches same station's daily_max on D-1)
    daily_map = dict(zip(zip(daily["station_label"], daily["date"]), daily["daily_max_wl_m"]))
    cross_err = 0
    for _, r in pairs.iterrows():
        if pd.notna(r["D_minus1_max_wl"]):
            dm1 = (datetime.date.fromisoformat(r["date_D"]) - datetime.timedelta(days=1)).isoformat()
            expected = daily_map.get((r["station_label"], dm1))
            if expected is None or abs(float(r["D_minus1_max_wl"]) - float(expected)) > 1e-6:
                cross_err += 1
    checks.append(("9_lags_within_station_only", cross_err == 0, f"lag_mismatch_rows={cross_err}"))

    # 10. No zero WL values in any WL column
    wl_cols = ["D_max_wl", "D_minus1_max_wl", "D_minus2_max_wl", "D_minus3_max_wl", "target_D1_max_wl"]
    n_zeros = int((pairs[wl_cols] <= 0.0).sum().sum())
    checks.append(("10_no_zero_wl_values", n_zeros == 0, f"zero_or_neg_wl_cells={n_zeros}"))

    all_pass = all(c[1] for c in checks)
    lines = [
        "# Milestone 2D.1 — Dataset Integrity Audit",
        "",
        f"Audited file: `data/processed/milestone_2d_1_regression_pairs.csv` ({len(pairs)} rows, {len(pairs.columns)} columns).",
        "",
        "| Check | Status | Details |",
        "|---|---|---|",
    ]
    for name, ok, detail in checks:
        status = "PASS" if ok else "FAIL"
        lines.append(f"| `{name}` | **{status}** | {detail} |")
        print(f"{name}: {status} ({detail})")

    lines.extend([
        "",
        "## Machine-Readable Summary",
        "",
        "```json",
        "{",
        f'  "total_pairs": {len(pairs)},',
        f'  "checks_total": {len(checks)},',
        f'  "checks_passed": {sum(1 for c in checks if c[1])},',
        f'  "overall_status": "{"PASS" if all_pass else "FAIL"}"',
        "}",
        "```",
    ])

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Wrote integrity audit to {OUT_MD} (overall={'PASS' if all_pass else 'FAIL'})")

if __name__ == "__main__":
    main()
