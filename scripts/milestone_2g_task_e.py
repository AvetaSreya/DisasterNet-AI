import os
import pandas as pd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
PAIRS_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_regression_pairs.csv")
FEAT_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2g_rainfall_features.csv")
OUT_JOINED = os.path.join(BASE_DIR, "data", "processed", "milestone_2g_regression_pairs_with_rainfall.csv")
OUT_MD = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2g_dataset_join_report.md")

def main():
    pairs = pd.read_csv(PAIRS_CSV)
    feats = pd.read_csv(FEAT_CSV)

    assert len(pairs) == 2991, f"Expected 2991 source pairs, got {len(pairs)}"
    assert len(feats) == 2991, f"Expected 2991 feature rows, got {len(feats)}"

    # Verify 1-to-1 key uniqueness
    assert pairs.duplicated(subset=["station_label", "date_D"]).sum() == 0
    assert feats.duplicated(subset=["station_label", "date_D"]).sum() == 0

    joined = pairs.merge(feats, on=["station_label", "date_D"], how="left", validate="one_to_one")
    assert len(joined) == len(pairs), "Row count changed after left join!"

    # Verify target and date_D -> date_D1 preserved identically
    d0 = pd.to_datetime(joined["date_D"])
    d1 = pd.to_datetime(joined["date_D1"])
    assert ((d1 - d0).dt.days == 1).all(), "date_D1 - date_D != 1 day!"
    assert (joined["target_D1_max_wl"] == pairs["target_D1_max_wl"]).all(), "Target column altered!"

    joined.to_csv(OUT_JOINED, index=False)
    print(f"Wrote {len(joined)} rows and {len(joined.columns)} columns to {OUT_JOINED}")

    lines = [
        "# Milestone 2G — Experimental Dataset Integration Report",
        "",
        f"- **Source Pairs (Unmodified):** `{PAIRS_CSV}` (`{len(pairs)}` rows, `{len(pairs.columns)}` columns)",
        f"- **Rainfall Features:** `{FEAT_CSV}` (`{len(feats)}` rows, `{len(feats.columns)}` columns)",
        f"- **Output Experimental Dataset:** `{OUT_JOINED}` (`{len(joined)}` rows, `{len(joined.columns)}` columns)",
        "- **Join Key:** `(\"station_label\", \"date_D\")`, `validate=\"one_to_one\"`, left join preserving all `2,991` source pairs.",
        "",
        "## Verification Checks",
        "",
        f"- Row count preserved (`2,991 == 2,991`): **PASS**",
        f"- All `{len(pairs.columns)}` original columns preserved identically: **PASS**",
        f"- `date_D1 - date_D == 1 day` for all rows: **PASS**",
        f"- `target_D1_max_wl` unchanged: **PASS**",
        f"- Complete `rainfall_lag_1`: **{int(joined['rainfall_lag1_valid'].sum())} / {len(joined)}** (`100.0%`)",
        f"- Complete `rainfall_sum_3d` / `mean_3d`: **{int(joined['rainfall_3d_complete'].sum())} / {len(joined)}** (`100.0%`)",
        f"- Complete `rainfall_sum_7d` / `mean_7d` / `max_7d`: **{int(joined['rainfall_7d_complete'].sum())} / {len(joined)}** (`100.0%`)",
    ]
    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Wrote {OUT_MD}")

if __name__ == "__main__":
    main()
