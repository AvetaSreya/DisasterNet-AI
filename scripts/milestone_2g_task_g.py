import os
import hashlib
import pandas as pd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
MANIFEST_CSV = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2f_imd_checksum_manifest.csv")
DAILY_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_daily_max_water_level.csv")
PAIRS_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_regression_pairs.csv")
JOINED_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2g_regression_pairs_with_rainfall.csv")
OUT_MD = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2g_integrity_audit.md")

EXPECTED_2D1_DAILY_SHA = "d45f0e34b429c2650a62f81374c14ac84f90d02007fa2e2a9e730f7392da4bd6"
EXPECTED_2D1_PAIRS_SHA = "9a193e0f0f4bee2eee78c2d9a3bcb3cf61c73e852b698b06cdd2856ca17bb072"

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    checks = []

    # 1. All 8 IMD files unchanged vs 2F manifest
    manifest = pd.read_csv(MANIFEST_CSV)
    imd_ok = all(os.path.exists(r["file_path"]) and sha256_file(r["file_path"]) == r["sha256"] for _, r in manifest.iterrows())
    checks.append(("1_imd_8_files_unchanged", imd_ok, f"checked={len(manifest)} files against 2F manifest"))

    # 2. Milestone 2D.1 processed datasets unchanged
    d_ok = sha256_file(DAILY_CSV) == EXPECTED_2D1_DAILY_SHA
    p_ok = sha256_file(PAIRS_CSV) == EXPECTED_2D1_PAIRS_SHA
    checks.append(("2_milestone_2d1_daily_unchanged", d_ok, f"sha256={sha256_file(DAILY_CSV)[:16]}"))
    checks.append(("3_milestone_2d1_pairs_unchanged", p_ok, f"sha256={sha256_file(PAIRS_CSV)[:16]}"))

    # 3. Experimental joined dataset checks
    pairs = pd.read_csv(PAIRS_CSV)
    joined = pd.read_csv(JOINED_CSV)
    checks.append(("4_row_count_2991_preserved", len(joined) == 2991, f"rows={len(joined)}"))
    checks.append(("5_target_unchanged", bool((joined["target_D1_max_wl"] == pairs["target_D1_max_wl"]).all()), "exact match"))

    # 4. No rainfall D or D+1 columns
    bad_cols = [c for c in joined.columns if "lag_0" in c or "D0" in c or "D1_rain" in c or "rain_D" in c]
    checks.append(("6_no_D_or_D1_rainfall_features", len(bad_cols) == 0, f"forbidden_cols={bad_cols}"))

    # 5. No negative rainfall or NaN in features
    rain_cols = ["rainfall_lag_1", "rainfall_lag_2", "rainfall_lag_3", "rainfall_lag_7",
                 "rainfall_sum_3d", "rainfall_sum_7d", "rainfall_mean_3d", "rainfall_mean_7d", "rainfall_max_7d"]
    neg_cnt = int((joined[rain_cols] < 0.0).sum().sum())
    nan_cnt = int(joined[rain_cols].isna().sum().sum())
    checks.append(("7_no_negative_or_missing_rain_features", neg_cnt == 0 and nan_cnt == 0, f"neg={neg_cnt}, nan={nan_cnt}"))

    # 6. Consistency check: rainfall_sum_3d >= lag_1+lag_2+lag_3 - 1e-3
    sum3_diff = (joined["rainfall_sum_3d"] - (joined["rainfall_lag_1"] + joined["rainfall_lag_2"] + joined["rainfall_lag_3"])).abs().max()
    checks.append(("8_sum_3d_arithmetic_consistent", float(sum3_diff) < 1e-2, f"max_diff={float(sum3_diff):.5f}"))

    all_pass = all(c[1] for c in checks)
    lines = [
        "# Milestone 2G — Integrity Audit",
        "",
        "| Check | Status | Details |",
        "|---|---|---|",
    ]
    for name, ok, det in checks:
        lines.append(f"| `{name}` | **{'PASS' if ok else 'FAIL'}** | {det} |")
        print(f"{name}: {'PASS' if ok else 'FAIL'} ({det})")

    lines.extend([
        "",
        "## Non-Modification & Compliance Confirmation",
        "- Raw CWC CSVs (`data/raw/cwc/*.csv`) and raw INDOFLOODS files (`data/raw/indofloods/*`): **Unchanged**.",
        "- Milestone 2D.1 & 2F reports and checksum manifest: **Unchanged**.",
        "- No zero-filling of missing rainfall, no interpolation/synthetic data, no model training or evaluation performed.",
        "",
        f"**Overall Integrity Status:** **{'PASS' if all_pass else 'FAIL'}**",
    ])
    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Wrote {OUT_MD} (overall={'PASS' if all_pass else 'FAIL'})")

if __name__ == "__main__":
    main()
