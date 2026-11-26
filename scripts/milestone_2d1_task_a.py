import os
import math
import pandas as pd

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
CWC_DIR = os.path.join(BASE_DIR, "data", "raw", "cwc")
INDO_META_PATH = os.path.join(BASE_DIR, "data", "raw", "indofloods", "metadata_indofloods.csv")
OUT_CSV = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2d_1_station_inclusion_register.csv")

TIME_COL = "Data Acquisition Time"
WL_COL = "River Water Level Telemetry Hourly (meter)"

def haversine_m(lat1, lon1, lat2, lon2):
    R = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))

def load_cwc(filename):
    path = os.path.join(CWC_DIR, filename)
    df = pd.read_csv(path)
    df["ts"] = pd.to_datetime(df[TIME_COL], format="%d-%m-%Y %H:%M", errors="coerce")
    df["wl"] = pd.to_numeric(df[WL_COL], errors="coerce")
    df["date"] = df["ts"].dt.date
    meta = {
        "station": str(df["Station"].iloc[0]).strip(),
        "river": str(df["River"].iloc[0]).strip(),
        "basin": str(df["Basin"].iloc[0]).strip(),
        "lat": float(df["Latitude"].iloc[0]),
        "lon": float(df["Longitude"].iloc[0]),
    }
    return df, meta

def count_pairs(dates_iterable):
    s = sorted(set(dates_iterable))
    return sum(1 for i in range(1, len(s)) if (s[i] - s[i - 1]).days == 1)

def main():
    indo = pd.read_csv(INDO_META_PATH)
    indo_map = {}
    for _, r in indo.iterrows():
        gid = str(r["GaugeID"]).strip()
        indo_map[gid] = r

    # Inspect Anandpur boundary
    a1_df, a1_meta = load_cwc("cwc_wl_anandpur_baitarani_1991_2020.csv")
    a2_df, a2_meta = load_cwc("cwc_wl_anandpur_baitarani_2021_2025.csv")

    a1_dates = set(a1_df["date"].dropna())
    a2_dates = set(a2_df["date"].dropna())
    date_overlap = sorted(a1_dates & a2_dates)
    ts_overlap = set(a1_df["ts"].dropna()) & set(a2_df["ts"].dropna())

    dist_files_m = haversine_m(a1_meta["lat"], a1_meta["lon"], a2_meta["lat"], a2_meta["lon"])
    g739 = indo_map.get("INDOFLOODS-gauge-739")
    dist_indo_1 = haversine_m(a1_meta["lat"], a1_meta["lon"], float(g739["Latitude"]), float(g739["Longitude"])) if g739 is not None else float("nan")
    dist_indo_2 = haversine_m(a2_meta["lat"], a2_meta["lon"], float(g739["Latitude"]), float(g739["Longitude"])) if g739 is not None else float("nan")

    combined_a_dates = a1_dates | a2_dates
    combined_a_pairs = count_pairs(combined_a_dates)

    boundary_note = (
        f"File1: {min(a1_dates)} to {max(a1_dates)} ({len(a1_dates)}d); "
        f"File2: {min(a2_dates)} to {max(a2_dates)} ({len(a2_dates)}d); "
        f"date_overlap={len(date_overlap)}, ts_overlap={len(ts_overlap)}; "
        f"coord_diff={dist_files_m:.2f}m, vs_gauge739={dist_indo_1:.2f}m/{dist_indo_2:.2f}m"
    )
    print("Anandpur boundary check:", boundary_note)

    specs = [
        {
            "station_label": "Anandpur",
            "files": "cwc_wl_anandpur_baitarani_1991_2020.csv; cwc_wl_anandpur_baitarani_2021_2025.csv",
            "gauge_num": "739",
            "match_category": "PROBABLE",
            "include_primary": True,
            "include_limited": False,
            "exclude_reason": "",
            "combined_obs_days": len(combined_a_dates),
            "combined_pairs_max": combined_a_pairs,
            "file_boundary_note": boundary_note,
            "meta": a1_meta,
        },
        {
            "station_label": "Jamsholaghat",
            "files": "cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv",
            "gauge_num": "727",
            "match_category": "CONFIRMED",
            "include_primary": True,
            "include_limited": False,
            "exclude_reason": "",
        },
        {
            "station_label": "Jenapur",
            "files": "cwc_wl_jenapur_1991_2020.csv",
            "gauge_num": "759",
            "match_category": "PROBABLE",
            "include_primary": True,
            "include_limited": False,
            "exclude_reason": "",
        },
        {
            "station_label": "Jamshedpur",
            "files": "cwc_wl_jamshedpur_subarnarekha_1991_2020.csv",
            "gauge_num": "308",
            "match_category": "CONFIRMED",
            "include_primary": True,
            "include_limited": False,
            "exclude_reason": "",
        },
        {
            "station_label": "Akhuapada",
            "files": "cwc_wl_akhuapada_1991_2020.csv",
            "gauge_num": "694",
            "match_category": "PROBABLE",
            "include_primary": False,
            "include_limited": True,
            "exclude_reason": "Limited coverage (2014 monsoon only, 78 obs days)",
        },
        {
            "station_label": "Rajghat",
            "files": "cwc_wl_rajghat_subarnarekha_1991_2020.csv",
            "gauge_num": "731",
            "match_category": "CONFIRMED",
            "include_primary": False,
            "include_limited": True,
            "exclude_reason": "Limited coverage (2014 monsoon only, 77 obs days)",
        },
        {
            "station_label": "Govindpur",
            "files": "cwc_wl_govindpur_burhabalang_1991_2020.csv",
            "gauge_num": "707",
            "match_category": "UNRESOLVED",
            "include_primary": False,
            "include_limited": False,
            "exclude_reason": "Unresolved station/basin identity (CWC Burhabalang vs INDOFLOODS Subernarekha gauge-707)",
        },
        {
            "station_label": "Adityapur (1991-2020)",
            "files": "cwc_wl_adityapur_subarnarekha_1991_2020.csv",
            "gauge_num": "None",
            "match_category": "REJECTED",
            "include_primary": False,
            "include_limited": False,
            "exclude_reason": "Rejected station identity (no INDOFLOODS match; anomalous max WL 624.0 m)",
        },
        {
            "station_label": "Adityapur (2021-2025)",
            "files": "cwc_wl_adityapur_subarnarekha_2021_2025.csv",
            "gauge_num": "None",
            "match_category": "REJECTED",
            "include_primary": False,
            "include_limited": False,
            "exclude_reason": "Systemic sensor failure (WL 125.29-1234.58 m, 9768 jumps >5m) and rejected station identity",
        },
    ]

    rows = []
    for sp in specs:
        if "meta" not in sp:
            df, meta = load_cwc(sp["files"])
            dates = set(df["date"].dropna())
            obs_days = len(dates)
            pairs_max = count_pairs(dates)
            note = f"Single file: {min(dates)} to {max(dates)}"
        else:
            meta = sp["meta"]
            obs_days = sp["combined_obs_days"]
            pairs_max = sp["combined_pairs_max"]
            note = sp["file_boundary_note"]

        rows.append({
            "station_label": sp["station_label"],
            "files": sp["files"],
            "gauge_num": sp["gauge_num"],
            "match_category": sp["match_category"],
            "river": meta["river"],
            "basin": meta["basin"],
            "include_primary": sp["include_primary"],
            "include_limited": sp["include_limited"],
            "exclude_reason": sp["exclude_reason"],
            "combined_obs_days": obs_days,
            "combined_pairs_max": pairs_max,
            "file_boundary_note": note,
        })

    out_df = pd.DataFrame(rows)
    out_df.to_csv(OUT_CSV, index=False)
    print(f"Wrote {len(out_df)} rows to {OUT_CSV}")
    print(out_df[["station_label", "gauge_num", "match_category", "include_primary", "include_limited", "combined_obs_days", "combined_pairs_max"]].to_string(index=False))

if __name__ == "__main__":
    main()
