import os
import shutil
import calendar
import hashlib
import inspect
import pandas as pd
import imdlib as imd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
FINAL_IMD_ROOT = os.path.join(BASE_DIR, "data", "raw", "imd")
FINAL_RAIN_DIR = os.path.join(FINAL_IMD_ROOT, "rain")
TMP_IMD_ROOT = os.path.join(FINAL_IMD_ROOT, "_tmp_download")
OUT_LOG = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2f_download_status.csv")

YEARS = [2014, 2019, 2021, 2022, 2023, 2024, 2025]

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    os.makedirs(FINAL_RAIN_DIR, exist_ok=True)
    os.makedirs(os.path.join(TMP_IMD_ROOT, "rain"), exist_ok=True)

    # Print imdlib source URL reference from installed library
    try:
        src = inspect.getsource(imd.get_data)
        for line in src.splitlines():
            if "http" in line or "imdpune" in line:
                print("imdlib URL ref:", line.strip())
    except Exception as e:
        print("Could not inspect imdlib.get_data:", e)

    rows = []
    for y in YEARS:
        final_path = os.path.join(FINAL_RAIN_DIR, f"{y}.grd")
        tmp_path = os.path.join(TMP_IMD_ROOT, "rain", f"{y}.grd")
        exp_days = 366 if calendar.isleap(y) else 365

        if os.path.exists(final_path):
            print(f"[{y}] Already exists at {final_path}; skipping download (never overwrite).")
            rows.append({
                "year": y, "status": "ALREADY_EXISTS", "path": final_path,
                "size_bytes": os.path.getsize(final_path), "sha256": sha256_file(final_path),
                "expected_days": exp_days, "error": "",
            })
            continue

        if os.path.exists(tmp_path):
            os.remove(tmp_path)

        try:
            print(f"[{y}] Downloading via imdlib.get_data('rain', {y}, {y}, fn_format='yearwise')...")
            imd.get_data("rain", y, y, fn_format="yearwise", file_dir=TMP_IMD_ROOT)
            if not os.path.exists(tmp_path):
                raise FileNotFoundError(f"Expected temp file not created: {tmp_path}")

            size_b = os.path.getsize(tmp_path)
            if size_b == 0:
                raise ValueError("Downloaded file is 0 bytes")

            # Verify readability before moving
            ds = imd.open_data("rain", y, y, "yearwise", TMP_IMD_ROOT).get_xarray()
            arr = ds["rain"].values
            if arr.shape[1:] != (129, 135):
                raise ValueError(f"Unexpected spatial shape {arr.shape}")

            shutil.move(tmp_path, final_path)
            h = sha256_file(final_path)
            print(f"[{y}] SUCCESS -> {final_path} (size={size_b}, shape={arr.shape}, sha256={h[:16]}...)")
            rows.append({
                "year": y, "status": "DOWNLOADED_VERIFIED", "path": final_path,
                "size_bytes": size_b, "sha256": h, "expected_days": exp_days, "error": "",
            })
        except Exception as e:
            print(f"[{y}] FAILED: {e}")
            rows.append({
                "year": y, "status": "FAILED", "path": "",
                "size_bytes": 0, "sha256": "", "expected_days": exp_days, "error": str(e),
            })

    # Clean up empty tmp dir if possible
    try:
        shutil.rmtree(TMP_IMD_ROOT, ignore_errors=True)
    except Exception:
        pass

    pd.DataFrame(rows).to_csv(OUT_LOG, index=False)
    print(f"Wrote {OUT_LOG}")

if __name__ == "__main__":
    main()
