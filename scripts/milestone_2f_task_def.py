import os
import calendar
import hashlib
import datetime
import numpy as np
import pandas as pd
import imdlib as imd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
OLD_IMD_ROOT = r"D:\DisasterNet-AI\data\raw\imd"
NEW_IMD_ROOT = os.path.join(BASE_DIR, "data", "raw", "imd")
CWC_DIR = os.path.join(BASE_DIR, "data", "raw", "cwc")
PAIRS_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_regression_pairs.csv")
DAILY_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_daily_max_water_level.csv")

OUT_INV = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2f_imd_acquisition_inventory.csv")
OUT_MANIFEST = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2f_imd_checksum_manifest.csv")
OUT_COV = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2f_rainfall_coverage_reassessment.csv")

YEAR_ROOTS = {
    2014: NEW_IMD_ROOT,
    2019: NEW_IMD_ROOT,
    2020: OLD_IMD_ROOT,
    2021: NEW_IMD_ROOT,
    2022: NEW_IMD_ROOT,
    2023: NEW_IMD_ROOT,
    2024: NEW_IMD_ROOT,
    2025: NEW_IMD_ROOT,
}

STATION_FILES = {
    "Anandpur": "cwc_wl_anandpur_baitarani_1991_2020.csv",
    "Jamsholaghat": "cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv",
    "Jenapur": "cwc_wl_jenapur_1991_2020.csv",
    "Jamshedpur": "cwc_wl_jamshedpur_subarnarekha_1991_2020.csv",
    "Akhuapada": "cwc_wl_akhuapada_1991_2020.csv",
    "Rajghat": "cwc_wl_rajghat_subarnarekha_1991_2020.csv",
}

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    inv_rows = []
    manifest_rows = []
    # Store valid dates per station (actually checking the station's nearest grid cell in each file!)
    station_valid_dates = {st: set() for st in STATION_FILES}
    station_valid_dates_2020 = {st: set() for st in STATION_FILES}

    # Get station lat/lon indices from 2020
    ds20 = imd.open_data("rain", 2020, 2020, "yearwise", OLD_IMD_ROOT).get_xarray()
    ref_lats = ds20["lat"].values
    ref_lons = ds20["lon"].values

    station_idx = {}
    for st, fn in STATION_FILES.items():
        cwc = pd.read_csv(os.path.join(CWC_DIR, fn), nrows=1)
        clat = float(cwc["Latitude"].iloc[0])
        clon = float(cwc["Longitude"].iloc[0])
        li = int(np.argmin(np.abs(ref_lats - clat)))
        lj = int(np.argmin(np.abs(ref_lons - clon)))
        station_idx[st] = (li, lj)

    for y in sorted(YEAR_ROOTS.keys()):
        root = YEAR_ROOTS[y]
        fpath = os.path.join(root, "rain", f"{y}.grd")
        size_b = os.path.getsize(fpath)
        h = sha256_file(fpath)
        exp_days = 366 if calendar.isleap(y) else 365

        ds = imd.open_data("rain", y, y, "yearwise", root).get_xarray()
        arr = ds["rain"].values
        lats = ds["lat"].values
        lons = ds["lon"].values
        times = pd.to_datetime(ds["time"].values)
        dates_list = list(times.date)

        n_days, n_lat, n_lon = arr.shape
        lat_match = bool(np.allclose(lats, ref_lats))
        lon_match = bool(np.allclose(lons, ref_lons))
        dup_dates = len(dates_list) - len(set(dates_list))
        missing_dates = exp_days - len(set(dates_list))

        miss_mask = (arr == -999.0) | np.isnan(arr)
        valid_vals = arr[~miss_mask]
        min_v = float(valid_vals.min())
        mean_v = float(valid_vals.mean())
        max_v = float(valid_vals.max())
        neg_invalid = int((valid_vals < 0.0).sum())
        inf_invalid = int(np.isinf(valid_vals).sum())

        integrity_pass = (
            n_days == exp_days
            and (n_lat, n_lon) == (129, 135)
            and lat_match
            and lon_match
            and dup_dates == 0
            and missing_dates == 0
            and neg_invalid == 0
            and inf_invalid == 0
        )

        # Check each station's nearest cell on each date of year y
        for st, (li, lj) in station_idx.items():
            s = arr[:, li, lj]
            for idx_d, d in enumerate(dates_list):
                val = s[idx_d]
                if not np.isnan(val) and val >= 0.0:
                    station_valid_dates[st].add(d)
                    if y == 2020:
                        station_valid_dates_2020[st].add(d)

        inv_rows.append({
            "year": y,
            "source_url": "https://imdpune.gov.in/cmpg/Griddata/rainfall.php (via imdlib v0.4.0)",
            "file_path": fpath,
            "format": "IMD binary (.grd) float32",
            "size_bytes": size_b,
            "expected_days": exp_days,
            "actual_days": n_days,
            "grid_shape": f"{n_days}x{n_lat}x{n_lon}",
            "lat_range": f"{float(lats.min())}-{float(lats.max())}",
            "lon_range": f"{float(lons.min())}-{float(lons.max())}",
            "lat_lon_match_2020": lat_match and lon_match,
            "dup_dates": dup_dates,
            "missing_dates": missing_dates,
            "valid_min_mm": round(min_v, 3),
            "valid_mean_mm": round(mean_v, 3),
            "valid_max_mm": round(max_v, 3),
            "neg_or_inf_invalid": neg_invalid + inf_invalid,
            "integrity_pass": integrity_pass,
            "status": "EXISTING_UNMODIFIED" if y == 2020 else "ACQUIRED_VERIFIED",
        })
        manifest_rows.append({
            "year": y,
            "filename": f"{y}.grd",
            "file_path": fpath,
            "size_bytes": size_b,
            "sha256": h,
        })

    pd.DataFrame(inv_rows).to_csv(OUT_INV, index=False)
    pd.DataFrame(manifest_rows).to_csv(OUT_MANIFEST, index=False)
    print("=== TASK D: IMD FILE INTEGRITY ===")
    print(pd.DataFrame(inv_rows)[["year", "size_bytes", "actual_days", "expected_days", "lat_lon_match_2020", "valid_min_mm", "valid_max_mm", "integrity_pass", "status"]].to_string(index=False))

    # Task E: Coverage Recalculation on unmodified milestone_2d_1_regression_pairs.csv
    pairs = pd.read_csv(PAIRS_CSV)
    pairs["d_obj"] = pd.to_datetime(pairs["date_D"]).dt.date
    pairs["year_D"] = pd.to_datetime(pairs["date_D"]).dt.year

    cov_rows = []
    def compute_cov(sub, scope_name, scenario_name, valid_map):
        n = len(sub)
        w1 = w3 = w7 = 0
        for _, r in sub.iterrows():
            st = r["station_label"]
            d = r["d_obj"]
            vset = valid_map[st]
            has1 = (d - datetime.timedelta(days=1)) in vset
            has3 = all((d - datetime.timedelta(days=k)) in vset for k in range(1, 4))
            has7 = all((d - datetime.timedelta(days=k)) in vset for k in range(1, 8))
            w1 += int(has1)
            w3 += int(has3)
            w7 += int(has7)
        cov_rows.append({
            "scenario": scenario_name,
            "scope": scope_name,
            "total_pairs": n,
            "complete_D1": w1,
            "pct_D1": round(100.0 * w1 / n, 2) if n else 0.0,
            "complete_D1_to_D3": w3,
            "pct_D1_to_D3": round(100.0 * w3 / n, 2) if n else 0.0,
            "complete_D1_to_D7": w7,
            "incomplete_D1_to_D7": n - w7,
            "pct_D1_to_D7": round(100.0 * w7 / n, 2) if n else 0.0,
        })

    for scen_name, vmap in [("1_existing_2020_only", station_valid_dates_2020), ("2_all_acquired_2014_2025", station_valid_dates)]:
        for st in ["Anandpur", "Jamsholaghat", "Jenapur", "Jamshedpur", "Akhuapada", "Rajghat"]:
            compute_cov(pairs[pairs["station_label"] == st], f"Station:{st}", scen_name, vmap)
        compute_cov(pairs[pairs["include_primary"] == True], "Group:Primary_Stations", scen_name, vmap)
        compute_cov(pairs[pairs["include_primary"] == False], "Group:Limited_Stations", scen_name, vmap)
        compute_cov(pairs, "Group:All_Included", scen_name, vmap)
        compute_cov(pairs[pairs["station_label"] == "Anandpur"], "Exploratory:Anandpur_2014_2025", scen_name, vmap)

    # Year-wise breakdown for all acquired years
    for y in sorted(pairs["year_D"].unique()):
        compute_cov(pairs[pairs["year_D"] == y], f"Year:{y}", "2_all_acquired_2014_2025", station_valid_dates)

    cov_df = pd.DataFrame(cov_rows)
    cov_df.to_csv(OUT_COV, index=False)
    print("\n=== TASK E: COVERAGE RECALCULATION ===")
    print(cov_df.to_string(index=False))

    # Task F: Baseline hash check
    print("\n=== TASK F: BASELINE INTEGRITY CHECK ===")
    print("2020.grd sha256:", sha256_file(os.path.join(OLD_IMD_ROOT, "rain", "2020.grd")))
    print("daily_max_wl sha256:", sha256_file(DAILY_CSV))
    print("regression_pairs sha256:", sha256_file(PAIRS_CSV))

if __name__ == "__main__":
    main()
