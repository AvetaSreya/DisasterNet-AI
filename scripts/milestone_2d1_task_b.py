import os
import pandas as pd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
CWC_DIR = os.path.join(BASE_DIR, "data", "raw", "cwc")
INDO_META_PATH = os.path.join(BASE_DIR, "data", "raw", "indofloods", "metadata_indofloods.csv")
OUT_LOG = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2d_1_anomaly_exclusion_log.csv")

TIME_COL = "Data Acquisition Time"
WL_COL = "River Water Level Telemetry Hourly (meter)"

INCLUDED_FILES = [
    ("Anandpur", "INDOFLOODS-gauge-739", "cwc_wl_anandpur_baitarani_1991_2020.csv"),
    ("Anandpur", "INDOFLOODS-gauge-739", "cwc_wl_anandpur_baitarani_2021_2025.csv"),
    ("Jamsholaghat", "INDOFLOODS-gauge-727", "cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv"),
    ("Jenapur", "INDOFLOODS-gauge-759", "cwc_wl_jenapur_1991_2020.csv"),
    ("Jamshedpur", "INDOFLOODS-gauge-308", "cwc_wl_jamshedpur_subarnarekha_1991_2020.csv"),
    ("Akhuapada", "INDOFLOODS-gauge-694", "cwc_wl_akhuapada_1991_2020.csv"),
    ("Rajghat", "INDOFLOODS-gauge-731", "cwc_wl_rajghat_subarnarekha_1991_2020.csv"),
]

EXCLUDED_FILES = [
    ("Govindpur", "cwc_wl_govindpur_burhabalang_1991_2020.csv", "FILE_EXCLUDED_IDENTITY", "Unresolved station/basin identity (CWC Burhabalang vs INDOFLOODS Subernarekha gauge-707)"),
    ("Adityapur (1991-2020)", "cwc_wl_adityapur_subarnarekha_1991_2020.csv", "FILE_EXCLUDED_IDENTITY", "Rejected station identity (no INDOFLOODS match; anomalous max WL 624.0 m)"),
    ("Adityapur (2021-2025)", "cwc_wl_adityapur_subarnarekha_2021_2025.csv", "FILE_EXCLUDED_SYSTEMIC", "Systemic telemetry failure (WL 125.29-1234.58 m, 9,768 consecutive-hour jumps >5 m) and rejected station identity"),
]

def main():
    indo = pd.read_csv(INDO_META_PATH).set_index("GaugeID")
    log_rows = []
    summary_rows = []

    for station, gid, fname in INCLUDED_FILES:
        path = os.path.join(CWC_DIR, fname)
        df = pd.read_csv(path)
        df["ts"] = pd.to_datetime(df[TIME_COL], format="%d-%m-%Y %H:%M", errors="coerce")
        df["wl"] = pd.to_numeric(df[WL_COL], errors="coerce")
        df = df.sort_values("ts").reset_index(drop=True)

        warn_lvl = float(indo.loc[gid, "Warning Level"])
        med_wl = float(df["wl"].median())
        low_thresh = med_wl - 10.0
        high_thresh = warn_lvl + 10.0

        n_nan = n_zero = n_low = n_high = 0

        for idx, row in df.iterrows():
            wl = row["wl"]
            ts_str = row["ts"].strftime("%Y-%m-%d %H:%M") if pd.notna(row["ts"]) else "NaT"
            if pd.isna(wl):
                n_nan += 1
                log_rows.append({
                    "file": fname, "station": station, "timestamp": ts_str,
                    "raw_wl": "NaN", "rule_applied": "QC_NAN_WL",
                    "exclusion_reason": "Missing or non-numeric water level value",
                    "action": "EXCLUDE_OBS",
                })
            elif wl <= 0.0:
                n_zero += 1
                log_rows.append({
                    "file": fname, "station": station, "timestamp": ts_str,
                    "raw_wl": wl, "rule_applied": "QC_ZERO_OR_NEGATIVE_WL",
                    "exclusion_reason": f"Zero/non-positive reading ({wl} m) physically implausible for gauge datum (median {med_wl:.2f} m); sensor-offline code",
                    "action": "EXCLUDE_OBS",
                })
            elif wl < low_thresh:
                n_low += 1
                log_rows.append({
                    "file": fname, "station": station, "timestamp": ts_str,
                    "raw_wl": wl, "rule_applied": "QC_DATUM_SHIFT_LOW",
                    "exclusion_reason": f"Low-datum outlier ({wl:.2f} m < median-10m={low_thresh:.2f} m); gauge-datum shift / relative-stage telemetry glitch",
                    "action": "EXCLUDE_OBS",
                })
            elif wl > high_thresh:
                n_high += 1
                log_rows.append({
                    "file": fname, "station": station, "timestamp": ts_str,
                    "raw_wl": wl, "rule_applied": "QC_GROSS_SPIKE",
                    "exclusion_reason": f"Gross physical spike ({wl:.2f} m > warning+10m={high_thresh:.2f} m)",
                    "action": "EXCLUDE_OBS",
                })

        valid = df[(df["wl"] > 0.0) & (df["wl"] >= low_thresh) & (df["wl"] <= high_thresh)].copy()
        valid["dt_hr"] = valid["ts"].diff().dt.total_seconds() / 3600.0
        valid["dwl"] = valid["wl"].diff().abs()
        n_jumps = int(((valid["dt_hr"] <= 1.5) & (valid["dwl"] > 5.0)).sum())

        summary_rows.append({
            "file": fname, "station": station, "total_rows": len(df),
            "nan_excl": n_nan, "zero_excl": n_zero, "low_datum_excl": n_low,
            "spike_excl": n_high, "valid_rows": len(valid),
            "valid_min": round(float(valid["wl"].min()), 3),
            "valid_max": round(float(valid["wl"].max()), 3),
            "post_qc_jumps_gt5m": n_jumps,
        })

    for station, fname, rule, reason in EXCLUDED_FILES:
        log_rows.append({
            "file": fname, "station": station, "timestamp": "ALL_TIMESTAMPS",
            "raw_wl": "FILE_LEVEL", "rule_applied": rule,
            "exclusion_reason": reason, "action": "EXCLUDE_FILE",
        })

    out_df = pd.DataFrame(log_rows)
    out_df.to_csv(OUT_LOG, index=False)
    print(pd.DataFrame(summary_rows).to_string(index=False))
    print(f"\nTotal log rows: {len(out_df)} -> {OUT_LOG}")

if __name__ == "__main__":
    main()
