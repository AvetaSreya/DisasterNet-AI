import os
import hashlib
import numpy as np
import pandas as pd
import imdlib as imd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
IMD_ROOT = r"D:\DisasterNet-AI\data\raw\imd"
GRD_2020 = r"D:\DisasterNet-AI\data\raw\imd\rain\2020.grd"
PAIRS_CSV = os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_regression_pairs.csv")
OUT_CSV = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2e_imd_coverage.csv")

def main():
    size_bytes = os.path.getsize(GRD_2020)
    with open(GRD_2020, "rb") as f:
        sha256 = hashlib.sha256(f.read()).hexdigest()

    # Open with imdlib (file_dir points to parent of 'rain/')
    data = imd.open_data("rain", 2020, 2020, "yearwise", IMD_ROOT)
    ds = data.get_xarray()
    print("xarray dataset:\n", ds)

    rain = ds["rain"]
    lats = ds["lat"].values
    lons = ds["lon"].values
    times = pd.to_datetime(ds["time"].values)

    arr = rain.values  # shape (time, lat, lon)
    n_days, n_lat, n_lon = arr.shape
    missing_mask = (arr == -999.0) | np.isnan(arr)
    valid_vals = arr[~missing_mask]

    # Check overlap with CWC regression pairs
    pairs = pd.read_csv(PAIRS_CSV)
    pairs["year_D"] = pd.to_datetime(pairs["date_D"]).dt.year
    pairs_2020 = pairs[pairs["year_D"] == 2020]
    cwc_dates_2020 = set(pd.to_datetime(pairs_2020["date_D"]).dt.date)
    imd_dates = set(times.date)
    overlap_dates = cwc_dates_2020 & imd_dates

    print(f"Shape: {arr.shape}, dates: {times.min().date()} to {times.max().date()}")
    print(f"Lat: {lats.min()} to {lats.max()} (step {np.diff(lats)[:2]})")
    print(f"Lon: {lons.min()} to {lons.max()} (step {np.diff(lons)[:2]})")
    print(f"Missing (-999.0 or NaN) cells: {missing_mask.sum()} / {arr.size} ({100*missing_mask.mean():.2f}%)")
    print(f"Valid rainfall: min={valid_vals.min():.3f}, mean={valid_vals.mean():.3f}, max={valid_vals.max():.3f}")
    print(f"2020 CWC regression pairs: {len(pairs_2020)}, unique date_D in 2020: {len(cwc_dates_2020)}, overlap with IMD 2020: {len(overlap_dates)}")

    row = {
        "file_path": GRD_2020,
        "format": "IMD binary (.grd) IEEE-754 float32",
        "size_bytes": size_bytes,
        "sha256_prefix": sha256[:16],
        "years_covered": "2020",
        "start_date": str(times.min().date()),
        "end_date": str(times.max().date()),
        "n_days": int(n_days),
        "spatial_res_deg": 0.25,
        "lat_min": float(lats.min()),
        "lat_max": float(lats.max()),
        "n_lat": int(n_lat),
        "lon_min": float(lons.min()),
        "lon_max": float(lons.max()),
        "n_lon": int(n_lon),
        "units": "mm/day",
        "missing_encoding": "-999.0",
        "time_convention": "08:30 IST ending 24-hour accumulation (date D = 08:30 IST D-1 to 08:30 IST D)",
        "readable_complete": True,
        "overlaps_cwc_pairs": len(overlap_dates) > 0,
        "cwc_2020_unique_dates": len(cwc_dates_2020),
        "cwc_2020_overlap_dates": len(overlap_dates),
        "cwc_2020_pairs_count": len(pairs_2020),
    }
    out_df = pd.DataFrame([row])
    out_df.to_csv(OUT_CSV, index=False)
    print(f"Wrote {OUT_CSV}")

if __name__ == "__main__":
    main()
