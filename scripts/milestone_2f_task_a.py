import os
import hashlib
import pandas as pd
import imdlib as imd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
OLD_DIR = r"D:\DisasterNet-AI"
GRD_2020 = os.path.join(OLD_DIR, "data", "raw", "imd", "rain", "2020.grd")
IMD_OLD_ROOT = os.path.join(OLD_DIR, "data", "raw", "imd")
NEW_IMD_RAIN_DIR = os.path.join(BASE_DIR, "data", "raw", "imd", "rain")

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    print("Active project root:", BASE_DIR, "exists:", os.path.exists(BASE_DIR))
    print("Previous workspace:", OLD_DIR, "exists:", os.path.exists(OLD_DIR))
    print("Active IMD rain dir:", NEW_IMD_RAIN_DIR, "exists:", os.path.exists(NEW_IMD_RAIN_DIR))
    print("2020.grd path:", GRD_2020, "exists:", os.path.exists(GRD_2020))

    size_2020 = os.path.getsize(GRD_2020)
    hash_2020 = sha256_file(GRD_2020)
    ds = imd.open_data("rain", 2020, 2020, "yearwise", IMD_OLD_ROOT).get_xarray()
    arr = ds["rain"].values
    print(f"2020.grd size={size_2020} bytes, sha256={hash_2020}")
    print(f"2020.grd shape={arr.shape}, lat=[{float(ds['lat'].min())}, {float(ds['lat'].max())}], lon=[{float(ds['lon'].min())}, {float(ds['lon'].max())}]")
    print(f"2020.grd dates={str(pd.to_datetime(ds['time'].values).min().date())} to {str(pd.to_datetime(ds['time'].values).max().date())}")

    # Baseline hashes for Task F integrity audit
    check_paths = [
        os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_daily_max_water_level.csv"),
        os.path.join(BASE_DIR, "data", "processed", "milestone_2d_1_regression_pairs.csv"),
    ]
    for p in check_paths:
        print(f"BASELINE_HASH {os.path.basename(p)}: {sha256_file(p)} (size={os.path.getsize(p)})")

if __name__ == "__main__":
    main()
