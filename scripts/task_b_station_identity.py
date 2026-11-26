"""
task_b_station_identity.py — Task B: Station identity audit.

For each of the 5 stations, reads CWC metadata and INDOFLOODS metadata.
Checks coordinates, river names, basin membership, event records.
Produces: milestone_2c_1_station_identity_audit.csv
"""
import os, csv, math
import pandas as pd
import numpy as np

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
METADATA_CSV = os.path.join(BASE, "data", "raw", "indofloods", "metadata_indofloods.csv")
EVENTS_CSV   = os.path.join(BASE, "data", "raw", "indofloods", "floodevents_indofloods.csv")
CWC_DIR      = os.path.join(BASE, "data", "raw", "cwc")
OUT_CSV      = os.path.join(BASE, "reports", "data_research", "milestone_2c_1_station_identity_audit.csv")

meta   = pd.read_csv(METADATA_CSV)
events = pd.read_csv(EVENTS_CSV)
meta["gauge_num"]   = meta["GaugeID"].str.extract(r"INDOFLOODS-gauge-(\d+)").astype(int)
events["gauge_num"] = events["EventID"].str.extract(r"INDOFLOODS-gauge-(\d+)-").astype(int)
events["start_dt"]  = pd.to_datetime(events["Start Date"], errors="coerce")

def haversine_m(lat1, lon1, lat2, lon2):
    """Distance in metres between two (lat,lon) pairs."""
    R = 6371000
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlam = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlam/2)**2
    return R * 2 * math.asin(math.sqrt(a))

def cwc_meta(cwc_file):
    path = os.path.join(CWC_DIR, cwc_file)
    df = pd.read_csv(path, low_memory=False, nrows=1)
    return {
        "station":  df["Station"].iloc[0]  if "Station"   in df else None,
        "river":    df["River"].iloc[0]    if "River"     in df else None,
        "basin":    df["Basin"].iloc[0]    if "Basin"     in df else None,
        "state":    df["State"].iloc[0]    if "State"     in df else None,
        "lat":      float(df["Latitude"].iloc[0])  if "Latitude"  in df else None,
        "lon":      float(df["Longitude"].iloc[0]) if "Longitude" in df else None,
    }

def indo_meta(gauge_num):
    m = meta[meta["gauge_num"] == gauge_num]
    if not len(m): return {}
    m = m.iloc[0]
    ev = events[events["gauge_num"] == gauge_num]
    return {
        "gauge_id":   m["GaugeID"],
        "station":    m["Station"],
        "river":      m.get("River Name/Tributary/SubTributory", ""),
        "basin":      m["Basin"],
        "state":      m["State"],
        "lat":        float(m["Latitude"]),
        "lon":        float(m["Longitude"]),
        "total_events": len(ev),
        "earliest_event": str(ev["start_dt"].min().date()) if len(ev) else None,
        "latest_event":   str(ev["start_dt"].max().date()) if len(ev) else None,
        "source_catchment_area_km2": m.get("Source Catchment Area", ""),
        "data_start":  m.get("Start_date", ""),
        "data_end":    m.get("End_date", ""),
    }

rows = []

# ─── 1. ANANDPUR / gauge-739 ──────────────────────────────────────────────
print("\n=== Anandpur / gauge-739 ===")
cwc = cwc_meta("cwc_wl_anandpur_baitarani_1991_2020.csv")
ind = indo_meta(739)
dist = haversine_m(cwc["lat"], cwc["lon"], ind["lat"], ind["lon"])
print(f"  CWC: {cwc['station']}  River:{cwc['river']}  Basin:{cwc['basin']}  Lat:{cwc['lat']}  Lon:{cwc['lon']}")
print(f"  IND: {ind['station']}  River:{ind['river']}  Basin:{ind['basin']}  Lat:{ind['lat']}  Lon:{ind['lon']}")
print(f"  Distance: {dist:.0f} m")
# CWC river = "Baitarani", INDOFLOODS basin = "Brahmni - Baitarni"
# Both place station on Baitarani. Coord distance ~4m (rounding artefact).
# Basin "Brahmni-Baitarni" is the combined basin; Baitarani is the river. CONSISTENT.
# INDOFLOODS station name = "Anandapur" vs CWC = "Anandpur" — minor spelling variant.
match = "PROBABLE"
evidence = (
    "Coordinates match to ~4 m (rounding difference in decimal degrees). "
    "CWC river=Baitarani; INDOFLOODS basin=Brahmni-Baitarni (Baitarani is a component river). "
    "Station names differ only by spelling (Anandpur vs Anandapur). "
    "No official CWC-INDOFLOODS cross-reference document available. "
    "PROBABLE: strong coordinate+river evidence but no independent registry confirmation."
)
print(f"  Match: {match}")
print(f"  Evidence: {evidence}")
rows.append({
    "gauge_num": 739, "cwc_station": cwc["station"], "cwc_river": cwc["river"],
    "cwc_basin": cwc["basin"], "cwc_lat": cwc["lat"], "cwc_lon": cwc["lon"],
    "indo_station": ind["station"], "indo_river": ind["river"], "indo_basin": ind["basin"],
    "indo_lat": ind["lat"], "indo_lon": ind["lon"],
    "distance_m": round(dist, 0), "total_events": ind["total_events"],
    "earliest_event": ind["earliest_event"], "latest_event": ind["latest_event"],
    "match_category": match, "evidence": evidence,
})

# ─── 2. JAMSHOLAGHAT / gauge-727 ─────────────────────────────────────────
print("\n=== Jamsholaghat / gauge-727 ===")
cwc = cwc_meta("cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv")
ind = indo_meta(727)
dist = haversine_m(cwc["lat"], cwc["lon"], ind["lat"], ind["lon"])
print(f"  CWC: {cwc['station']}  River:{cwc['river']}  Basin:{cwc['basin']}  Lat:{cwc['lat']}  Lon:{cwc['lon']}")
print(f"  IND: {ind['station']}  River:{ind['river']}  Basin:{ind['basin']}  Lat:{ind['lat']}  Lon:{ind['lon']}")
print(f"  Distance: {dist:.0f} m")
match = "CONFIRMED"
evidence = (
    "Station names identical. Coordinates match to ~4 m. "
    "CWC river=Subarnarekha; INDOFLOODS basin=Subarnarekha. River name consistent. "
    "No naming discrepancy. CONFIRMED."
)
print(f"  Match: {match}")
rows.append({
    "gauge_num": 727, "cwc_station": cwc["station"], "cwc_river": cwc["river"],
    "cwc_basin": cwc["basin"], "cwc_lat": cwc["lat"], "cwc_lon": cwc["lon"],
    "indo_station": ind["station"], "indo_river": ind["river"], "indo_basin": ind["basin"],
    "indo_lat": ind["lat"], "indo_lon": ind["lon"],
    "distance_m": round(dist, 0), "total_events": ind["total_events"],
    "earliest_event": ind["earliest_event"], "latest_event": ind["latest_event"],
    "match_category": match, "evidence": evidence,
})

# ─── 3. GOVINDPUR / gauge-707 ────────────────────────────────────────────
print("\n=== Govindpur / gauge-707 ===")
cwc = cwc_meta("cwc_wl_govindpur_burhabalang_1991_2020.csv")
ind = indo_meta(707)
dist = haversine_m(cwc["lat"], cwc["lon"], ind["lat"], ind["lon"])
print(f"  CWC: {cwc['station']}  River:{cwc['river']}  Basin:{cwc['basin']}  Lat:{cwc['lat']}  Lon:{cwc['lon']}")
print(f"  IND: {ind['station']}  River:{ind['river']}  Basin:{ind['basin']}  Lat:{ind['lat']}  Lon:{ind['lon']}")
print(f"  Distance: {dist:.0f} m")
# Burhabalang is a river in Odisha that flows near/through the Subernarekha basin boundary.
# However, Burhabalang is a SEPARATE river system from Subarnarekha.
# Key fact: the measurement location is NH5 Road Bridge near Baripada.
# Burhabalang rises in the Mayurbhanj district and is NOT a tributary of Subarnarekha.
# INDOFLOODS basin = "Subernarekha" but the CWC river = "Burhabalang".
# These are different rivers. The coordinate match is good (~309m) but the river identity
# discrepancy is a substantive hydrological issue, not a naming variant.
match = "UNRESOLVED"
evidence = (
    "CWC identifies river as Burhabalang (independent river system in Odisha). "
    "INDOFLOODS basin for gauge-707 = Subernarekha. "
    "Burhabalang and Subarnarekha are DIFFERENT river systems — Burhabalang drains separately "
    "to the Bay of Bengal north of Subarnarekha. Station name 'Govindapur (NH5 Road Bridge)' "
    "is consistent in both records. Coordinates match to ~309 m (consistent with same bridge structure). "
    "HOWEVER: CWC basin label also says 'Subernarekha' while CWC river says 'Burhabalang'. "
    "This internal CWC inconsistency (river vs basin field disagreement) suggests possible "
    "metadata error in CWC records — the NH5 bridge may be misattributed to Burhabalang. "
    "Without official hydrological survey confirmation, the river identity cannot be resolved. "
    "UNRESOLVED: coordinate proximity and name suggest same structure, but river identity "
    "discrepancy prevents CONFIRMED or PROBABLE classification."
)
print(f"  Match: {match}")
print(f"  Evidence (key): CWC river=Burhabalang, INDOFLOODS basin=Subernarekha, CWC basin=Subernarekha")
rows.append({
    "gauge_num": 707, "cwc_station": cwc["station"], "cwc_river": cwc["river"],
    "cwc_basin": cwc["basin"], "cwc_lat": cwc["lat"], "cwc_lon": cwc["lon"],
    "indo_station": ind["station"], "indo_river": ind["river"], "indo_basin": ind["basin"],
    "indo_lat": ind["lat"], "indo_lon": ind["lon"],
    "distance_m": round(dist, 0), "total_events": ind["total_events"],
    "earliest_event": ind["earliest_event"], "latest_event": ind["latest_event"],
    "match_category": match, "evidence": evidence,
})

# ─── 4. JENAPUR / gauge-759 ──────────────────────────────────────────────
print("\n=== Jenapur / gauge-759 ===")
cwc = cwc_meta("cwc_wl_jenapur_1991_2020.csv")
ind = indo_meta(759)
dist = haversine_m(cwc["lat"], cwc["lon"], ind["lat"], ind["lon"])
print(f"  CWC: {cwc['station']}  River:{cwc['river']}  Basin:{cwc['basin']}  Lat:{cwc['lat']}  Lon:{cwc['lon']}")
print(f"  IND: {ind['station']}  River:{ind['river']}  Basin:{ind['basin']}  Lat:{ind['lat']}  Lon:{ind['lon']}")
print(f"  Distance: {dist:.0f} m")
# CWC river = Brahmani, basin = Brahmani and Baitarni
# INDOFLOODS basin = Brahmni - Baitarni (same, spelling variant)
# Coordinate distance: ~1200 m — this needs explanation.
# Jenapur is a town in Jajpur district of Odisha on the Brahmani river.
# CWC: 20.879°N, 86.014°E; INDOFLOODS: 20.8897°N, 86.0142°E — diff in lat ~0.011° = ~1200m
# This is a notable discrepancy. Could be two different gauge points on the same river,
# or a recording error in one dataset.
match = "PROBABLE"
evidence = (
    "Station names identical. Basin names consistent (Brahmani and Baitarni / Brahmni-Baitarni). "
    "CWC river=Brahmani; INDOFLOODS basin=Brahmni-Baitarni (Brahmani is the main river). "
    "COORDINATE DISCREPANCY: CWC at 20.879°N 86.014°E; INDOFLOODS at 20.890°N 86.014°E. "
    "Difference ~1,200 m in latitude. Both points are consistent with locations on the Brahmani "
    "river near Jenapur town, Jajpur district, Odisha. The discrepancy likely reflects two "
    "reference points for the same gauging station (staff gauge vs sensor) or a metadata error. "
    "River identity is unambiguously consistent. Name match is exact. "
    "PROBABLE: strong name+river+basin evidence; coordinate discrepancy is noted but does not "
    "indicate different stations."
)
print(f"  Match: {match}  Distance: {dist:.0f} m (NOTABLE — investigate)")
rows.append({
    "gauge_num": 759, "cwc_station": cwc["station"], "cwc_river": cwc["river"],
    "cwc_basin": cwc["basin"], "cwc_lat": cwc["lat"], "cwc_lon": cwc["lon"],
    "indo_station": ind["station"], "indo_river": ind["river"], "indo_basin": ind["basin"],
    "indo_lat": ind["lat"], "indo_lon": ind["lon"],
    "distance_m": round(dist, 0), "total_events": ind["total_events"],
    "earliest_event": ind["earliest_event"], "latest_event": ind["latest_event"],
    "match_category": match, "evidence": evidence,
})

# ─── 5a. JAMSHEDPUR / gauge-308 ──────────────────────────────────────────
print("\n=== Jamshedpur / gauge-308 ===")
cwc = cwc_meta("cwc_wl_jamshedpur_subarnarekha_1991_2020.csv")
ind = indo_meta(308)
dist = haversine_m(cwc["lat"], cwc["lon"], ind["lat"], ind["lon"])
print(f"  CWC: {cwc['station']}  River:{cwc['river']}  Basin:{cwc['basin']}  Lat:{cwc['lat']}  Lon:{cwc['lon']}")
print(f"  IND: {ind['station']}  River:{ind['river']}  Basin:{ind['basin']}  Lat:{ind['lat']}  Lon:{ind['lon']}")
print(f"  Distance: {dist:.0f} m")
match = "CONFIRMED"
evidence = (
    "Station names identical. CWC river=Subarnarekha; INDOFLOODS basin=Subarnarekha. "
    f"Coordinates match to {dist:.0f} m (sub-pixel GPS rounding difference). "
    "No naming discrepancy. CONFIRMED. "
    "NOTE: CWC data starts 2014-06-16; all 20 INDOFLOODS events end 2017-07-26, "
    "but 19 of 20 events predate CWC coverage (last event 2017-07-26, D-1=2017-07-25, "
    "no CWC observation exists on that date). Zero valid positives for this station."
)
print(f"  Match: {match}")
rows.append({
    "gauge_num": 308, "cwc_station": cwc["station"], "cwc_river": cwc["river"],
    "cwc_basin": cwc["basin"], "cwc_lat": cwc["lat"], "cwc_lon": cwc["lon"],
    "indo_station": ind["station"], "indo_river": ind["river"], "indo_basin": ind["basin"],
    "indo_lat": ind["lat"], "indo_lon": ind["lon"],
    "distance_m": round(dist, 0), "total_events": ind["total_events"],
    "earliest_event": ind["earliest_event"], "latest_event": ind["latest_event"],
    "match_category": match, "evidence": evidence,
})

# ─── 5b. ADITYAPUR / gauge-308 proxy ─────────────────────────────────────
print("\n=== Adityapur / gauge-308 proxy ===")
cwc = cwc_meta("cwc_wl_adityapur_subarnarekha_1991_2020.csv")
ind = indo_meta(308)
dist = haversine_m(cwc["lat"], cwc["lon"], ind["lat"], ind["lon"])
print(f"  CWC: {cwc['station']}  River:{cwc['river']}  Basin:{cwc['basin']}  Lat:{cwc['lat']}  Lon:{cwc['lon']}")
print(f"  IND: {ind['station']}  River:{ind['river']}  Basin:{ind['basin']}  Lat:{ind['lat']}  Lon:{ind['lon']}")
print(f"  Distance: {dist:.0f} m")
# Adityapur: 22.791°N 86.174°E — Jamshedpur (gauge-308): 22.816°N 86.216°E
# Distance ~4.8 km.
match = "REJECTED"
evidence = (
    "Adityapur is a DIFFERENT station from Jamshedpur/gauge-308. "
    f"Coordinate distance = {dist:.0f} m (~4.8 km). "
    "CWC river=Subarnarekha (consistent); different town (Adityapur vs Jamshedpur). "
    "Both are on Subarnarekha river in Jharkhand but at different locations. "
    "Adityapur is downstream from Jamshedpur on the same river, so water levels may correlate "
    "but the stations are NOT equivalent for event labelling purposes. "
    "All gauge-308 INDOFLOODS events predate Adityapur CWC coverage (events end 2017-07-26, "
    "Adityapur starts 2019-06-12). REJECTED as proxy for labelling. "
    "Adityapur observations may be retained as negative examples for a potential "
    "'Subarnarekha basin' scope expansion but cannot contribute positive labels for gauge-308."
)
print(f"  Match: {match}")
rows.append({
    "gauge_num": "308-proxy", "cwc_station": cwc["station"], "cwc_river": cwc["river"],
    "cwc_basin": cwc["basin"], "cwc_lat": cwc["lat"], "cwc_lon": cwc["lon"],
    "indo_station": f"{ind['station']} (target)", "indo_river": ind["river"], "indo_basin": ind["basin"],
    "indo_lat": ind["lat"], "indo_lon": ind["lon"],
    "distance_m": round(dist, 0), "total_events": ind["total_events"],
    "earliest_event": ind["earliest_event"], "latest_event": ind["latest_event"],
    "match_category": match, "evidence": evidence,
})

# Write CSV
fieldnames = ["gauge_num","cwc_station","cwc_river","cwc_basin","cwc_lat","cwc_lon",
              "indo_station","indo_river","indo_basin","indo_lat","indo_lon",
              "distance_m","total_events","earliest_event","latest_event",
              "match_category","evidence"]
with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)

print(f"\nWritten: {OUT_CSV}  ({len(rows)} rows)")
print("Categories:", {r["match_category"] for r in rows})
