import os
import hashlib
import zipfile
import pandas as pd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
OLD_IMD_RAIN = r"D:\DisasterNet-AI\data\raw\imd\rain"
NEW_IMD_RAIN = os.path.join(BASE_DIR, "data", "raw", "imd", "rain")
MANIFEST_CSV = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2f_imd_checksum_manifest.csv")
SHP_ZIP = os.path.join(BASE_DIR, "data", "raw", "indofloods", "catchments_shapefiles_indofloods.zip")
PAIRS_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_regression_pairs.csv")
REGISTER_CSV = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2d_1_station_inclusion_register.csv")
OUT_MD = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2g_source_verification.md")

INCLUDED_GAUGES = [
    ("Anandpur", "INDOFLOODS-gauge-739"),
    ("Jamsholaghat", "INDOFLOODS-gauge-727"),
    ("Jenapur", "INDOFLOODS-gauge-759"),
    ("Jamshedpur", "INDOFLOODS-gauge-308"),
    ("Akhuapada", "INDOFLOODS-gauge-694"),
    ("Rajghat", "INDOFLOODS-gauge-731"),
]

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    manifest = pd.read_csv(MANIFEST_CSV)
    imd_rows = []
    all_imd_ok = True
    for _, r in manifest.iterrows():
        y = int(r["year"])
        fpath = r["file_path"]
        exists = os.path.exists(fpath)
        actual_sha = sha256_file(fpath) if exists else "MISSING"
        match = (actual_sha == r["sha256"])
        if not match:
            all_imd_ok = False
        # Also check if file exists in the other workspace
        other_path = os.path.join(OLD_IMD_RAIN if NEW_IMD_RAIN in fpath else NEW_IMD_RAIN, f"{y}.grd")
        other_exists = os.path.exists(other_path)
        imd_rows.append((y, fpath, os.path.getsize(fpath) if exists else 0, actual_sha, match, other_exists))
        print(f"IMD {y}: match={match}, other_ws_exists={other_exists}, path={fpath}")

    # Check catchment polygons
    with zipfile.ZipFile(SHP_ZIP) as zf:
        znames = set(zf.namelist())
    poly_rows = []
    all_poly_ok = True
    for st, gid in INCLUDED_GAUGES:
        shp_name = f"catchments_shapefiles_indofloods/{gid}.shp"
        ok = shp_name in znames
        if not ok:
            all_poly_ok = False
        poly_rows.append((st, gid, shp_name, ok))

    # Check regression pairs & station register
    pairs = pd.read_csv(PAIRS_CSV)
    reg = pd.read_csv(REGISTER_CSV)
    pairs_sha = sha256_file(PAIRS_CSV)

    lines = [
        "# Milestone 2G — Workspace & Source Verification",
        "",
        f"- **Active Workspace:** `{BASE_DIR}`",
        f"- **IMD 2020 Source Location:** `{OLD_IMD_RAIN}\\2020.grd` (verified via Milestone 2F checksum manifest; not copied or overwritten)",
        f"- **IMD 2014, 2019, 2021–2025 Location:** `{NEW_IMD_RAIN}`",
        f"- **All 8 IMD Checksums Match Manifest:** **{'YES' if all_imd_ok else 'NO'}**",
        f"- **All 6 Catchment Polygons Present:** **{'YES' if all_poly_ok else 'NO'}** (`{SHP_ZIP}`)",
        f"- **Regression Pairs Source:** `{PAIRS_CSV}` (`{len(pairs)}` rows, SHA-256 `{pairs_sha}`)",
        f"- **Station Inclusion Register:** `{REGISTER_CSV}` (`{len(reg)}` rows)",
        "",
        "## IMD Checksum Verification",
        "",
        "| Year | Verified Path | Size (bytes) | SHA-256 (prefix) | Matches 2F Manifest | Present in Other Workspace |",
        "|---:|---|---:|---|---|---|",
    ]
    for y, fp, sz, sha, m, oe in imd_rows:
        lines.append(f"| {y} | `{fp}` | {sz:,} | `{sha[:16]}` | **{'PASS' if m else 'FAIL'}** | {'Yes' if oe else 'No'} |")

    lines.extend([
        "",
        "## Catchment Polygon Verification",
        "",
        "| Station | Gauge ID | Shapefile Entry | Present |",
        "|---|---|---|---|",
    ])
    for st, gid, sn, ok in poly_rows:
        lines.append(f"| {st} | `{gid}` | `{sn}` | **{'PASS' if ok else 'FAIL'}** |")

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Wrote {OUT_MD}")

if __name__ == "__main__":
    main()
