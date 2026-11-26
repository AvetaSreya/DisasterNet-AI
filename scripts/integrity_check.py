"""
integrity_check.py — SHA-256 byte-for-byte comparison of originals vs review package copies.
"""
import hashlib
import os
import csv
import sys

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
PKG  = os.path.join(BASE, "reports", "data_research", "milestone_2c_review_package")
CWC_SRC  = os.path.join(BASE, "data", "raw", "cwc")
CWC_DEST = os.path.join(PKG, "cwc_observations")

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

pairs = [
    # (original, copy)
    (os.path.join(BASE, "data", "raw", "indofloods", "floodevents_indofloods.csv"),
     os.path.join(PKG, "floodevents_indofloods.csv")),
    (os.path.join(BASE, "data", "raw", "indofloods", "metadata_indofloods.csv"),
     os.path.join(PKG, "metadata_indofloods.csv")),
    (os.path.join(BASE, "reports", "data_research", "all_14_gauges_audit.csv"),
     os.path.join(PKG, "all_14_gauges_audit.csv")),
    (os.path.join(BASE, "reports", "data_research", "alternative_basin_feasibility.csv"),
     os.path.join(PKG, "alternative_basin_feasibility.csv")),
    (os.path.join(BASE, "data", "raw", "cwc", "cwc_all_enumerated_stations.csv"),
     os.path.join(PKG, "cwc_all_enumerated_stations.csv")),
    (os.path.join(BASE, "reports", "data_research", "milestone_2c_recommendation.md"),
     os.path.join(PKG, "milestone_2c_recommendation.md")),
    (os.path.join(BASE, "reports", "data_research", "training_readiness_assessment.md"),
     os.path.join(PKG, "training_readiness_assessment.md")),
    (os.path.join(BASE, "reports", "data_research", "expanded_station_matching.md"),
     os.path.join(PKG, "expanded_station_matching.md")),
    (os.path.join(BASE, "reports", "data_research", "download_inventory.csv"),
     os.path.join(PKG, "download_inventory.csv")),
    (os.path.join(BASE, "reports", "data_research", "cwc_real_data_coverage.csv"),
     os.path.join(PKG, "cwc_real_data_coverage.csv")),
]

# CWC observation files
cwc_files = sorted(f for f in os.listdir(CWC_SRC) if f.startswith("cwc_wl_") and f.endswith(".csv"))
for fn in cwc_files:
    pairs.append((os.path.join(CWC_SRC, fn), os.path.join(CWC_DEST, fn)))

results = []
all_ok = True
for orig, copy in pairs:
    name = os.path.basename(orig)
    if not os.path.exists(orig):
        print(f"MISSING_ORIGINAL  {name}")
        all_ok = False
        results.append({"file": name, "status": "MISSING_ORIGINAL", "orig_sha256": "", "copy_sha256": "", "orig_bytes": 0, "copy_bytes": 0})
        continue
    if not os.path.exists(copy):
        print(f"MISSING_COPY      {name}")
        all_ok = False
        results.append({"file": name, "status": "MISSING_COPY", "orig_sha256": "", "copy_sha256": "", "orig_bytes": 0, "copy_bytes": 0})
        continue
    h_orig = sha256(orig)
    h_copy = sha256(copy)
    orig_sz = os.path.getsize(orig)
    copy_sz = os.path.getsize(copy)
    ok = (h_orig == h_copy)
    status = "OK" if ok else "MISMATCH"
    if not ok:
        all_ok = False
    print(f"{status:9s}  {name}  ({orig_sz} bytes)")
    if not ok:
        print(f"           orig: {h_orig}")
        print(f"           copy: {h_copy}")
    results.append({
        "file": name, "status": status,
        "orig_sha256": h_orig, "copy_sha256": h_copy,
        "orig_bytes": orig_sz, "copy_bytes": copy_sz
    })

out_csv = os.path.join(PKG, "integrity_manifest.csv")
with open(out_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["file","status","orig_bytes","copy_bytes","orig_sha256","copy_sha256"])
    w.writeheader()
    w.writerows(results)

print()
print(f"Integrity manifest written: {out_csv}")
print(f"Total files checked: {len(results)}")
if all_ok:
    print("ALL FILES: byte-for-byte MATCH confirmed.")
else:
    print("WARNING: One or more files failed integrity check.")
    sys.exit(1)
