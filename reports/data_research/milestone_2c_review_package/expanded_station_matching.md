# Expanded Station Matching Report
**DisasterNet AI — Milestone 2C, Task 1**  
**Date:** 2026-11-16  
**Method:** Systematic CKAN API enumeration + coordinate proximity matching

---

## 1. All 14 Watershed Stations — Full Audit

The Phase-1 "14 watershed stations" covers all INDOFLOODS open-privacy gauges in Odisha, Chhattisgarh and Jharkhand that fall within the broader Mahanadi drainage region.

| # | INDOFLOODS Gauge | Station | River | Basin | State | Lat | Lon | Total Events | Severe | Span (yr) | INDOFLOODS Record |
|---|-----------------|---------|-------|-------|-------|-----|-----|-------------|--------|-----------|-------------------|
| 1 | gauge-130 | Jagdalpur | Godavari/Indravati | Godavari | Chhattisgarh | 19.108 | 82.023 | **123** | 63 | 54.5 | 1965–2020 |
| 2 | gauge-85 | Srikakulam | Nagavali | East-flowing (MH–Pennar) | Andhra Pradesh | 18.313 | 83.884 | **83** | 25 | 29.6 | 1990–2020 |
| 3 | gauge-739 | Anandapur | Baitarani | Brahmni–Baitarni | Odisha | 21.211 | 86.121 | **78** | 43 | 44.9 | 1972–2020 |
| 4 | gauge-707 | Govindapur (NH5) | Burhabalang | Subernarekha | Odisha | 21.550 | 86.920 | **48** | 8 | 24.2 | 1992–2020 |
| 5 | gauge-768 | Kashinagar | Vamsadhara | East-flowing (MH–Pennar) | Odisha | 18.848 | 83.873 | **45** | 18 | 5.9 | 2014–2020 |
| 6 | gauge-715 | Purushottampur | Rushikulya | East-flowing (MH–Pennar) | Odisha | 19.517 | 84.883 | **34** | 11 | 28.1 | 1989–2020 |
| 7 | gauge-724 | Gunupur | Vamsadhara | East-flowing (MH–Pennar) | Odisha | 19.083 | 83.806 | **28** | 13 | 27.0 | 1989–2020 |
| 8 | gauge-759 | Jenapur | Brahmani | Brahmni–Baitarni | Odisha | 20.890 | 86.014 | **28** | 4 | 26.0 | 1990–2020 |
| 9 | gauge-308 | Jamshedpur | Subarnarekha | Subarnarekha | Jharkhand | 22.816 | 86.216 | **20** | 10 | 43.9 | 1972–2020 |
| 10 | gauge-727 | Jamsholaghat | Subarnarekha | Subarnarekha | Odisha | 22.220 | 86.717 | **18** | 10 | 15.2 | 2004–2020 |
| 11 | gauge-731 | Rajghat | Subarnarekha | Subarnarekha | Odisha | 21.768 | 87.164 | **11** | 5 | 1.2 | 2017–2020 |
| 12 | gauge-705 | Rengali dam u/s | Brahmani | Brahmani and Baitarni | Odisha | 21.290 | 85.030 | 1 | 1 | 0 | 2018–2019 |
| 13 | gauge-694 | Akhuapada | Baitarani | Brahmni–Baitarni | Odisha | 20.917 | 86.280 | 1 | 1 | 0 | 2018–2020 |
| 14 | gauge-734 | Naraj | Mahanadi | Mahanadi | Odisha | 20.475 | 85.775 | 1 | 0 | 0 | 2018–2020 |

**Totals:** 519 events, 14 open stations, event span 1965–2020.

---

## 2. CWC NWDP CKAN — Actual Station Coverage

CKAN API enumeration was performed across all 5 relevant resources.

> [!WARNING]
> **Critical finding:** The NWDP CKAN Datastore holds telemetry data from a very small subset of CWC gauges.  
> The vast majority of historical CWC daily gauge-book records are NOT in CKAN.

### Water Level — Brahmani and Baitarni

| Resource | Total Rows | Stations Found in API | Corresponding INDOFLOODS |
|----------|-----------|----------------------|--------------------------|
| 1991–2020 | 193,684 | Akhuapada, Altuma | Akhuapada = gauge-694 (confirmed) |
| 2021–2025 | 395,447 | Akhuapada only | Same |

Akhuapada downloaded (2B): 1,809 rows, 78 days (2014-06-16 to 2014-09-26).  
Altuma: Coordinate query returned 0 rows (station present but filter matched nothing).

### Water Level — Subernarekha

| Resource | Total Rows | Stations Found in API | Corresponding INDOFLOODS |
|----------|-----------|----------------------|--------------------------|
| 1991–2020 | 177,696 | **Adityapur** (Jharkhand, 22.791°N 86.174°E) | ≈ gauge-308 Jamshedpur (4.8 km, same river) |
| 2021–2025 | 421,469 | Enumeration pending (network timeout) | — |

### Discharge — Odisha

| Resource | Total Rows | Stations Found |
|----------|-----------|---------------|
| 1970–2025 | 43,537 | Champua_1 (Odisha, Jharkhand border) |

### Stations NOT found in any CKAN resource

| Station | INDOFLOODS Events | Why Not in CKAN |
|---------|-----------------|----------------|
| Anandapur | 78 | Brahmani CKAN has only Akhuapada & Altuma |
| Jagdalpur | 123 | No CG/Godavari WL resource in CKAN |
| Srikakulam | 83 | No AP East-flowing WL resource in CKAN |
| Govindapur | 48 | CKAN Subernarekha has only Adityapur |
| Kashinagar, Purushottampur, Gunupur | 45, 34, 28 | No dedicated CKAN resource |
| Jenapur (2021–2025) | — | Jenapur not in Brahmani 2021–2025 |
| Jamsholaghat, Rajghat | 18, 11 | CKAN Subernarekha has only Adityapur |

---

## 3. Geographic Matching — Adityapur vs. INDOFLOODS Jamshedpur

| Attribute | CWC CKAN (Adityapur) | INDOFLOODS (Jamshedpur, gauge-308) |
|-----------|---------------------|-----------------------------------|
| Latitude | 22.7914° N | 22.8156° N |
| Longitude | 86.1736° E | 86.2161° E |
| Haversine distance | — | **4.8 km** |
| River | Subarnarekha | Subarnarekha |
| State | Jharkhand | Jharkhand |
| Basin | Subernarekha | Subarnarekha |

**Match confidence: HIGH** — same river, same state, 4.8 km separation (within typical station-to-station administrative name variation).

> [!NOTE]
> CWC stations are sometimes listed under the nearest town (Adityapur industrial township)
> while INDOFLOODS uses the district headquarters name (Jamshedpur).
> The 4.8 km gap is consistent with the gauge being located between the two settlements.
> River identity (Subarnarekha) is confirmed in both records.

---

## 4. Revised CKAN Match Table — All 14 Stations

| Station | INDOFLOODS Events | CKAN Resource | CKAN Station | Confidence | Action |
|---------|-----------------|--------------|--------------|-----------|--------|
| Jagdalpur | 123 | NONE | — | NONE | India-WRIS only |
| Srikakulam | 83 | NONE | — | NONE | India-WRIS only |
| Anandapur | 78 | NONE (not in Brahmani CKAN) | — | NONE | India-WRIS only |
| Govindapur | 48 | NONE (not in Subernarekha CKAN) | — | NONE | India-WRIS only |
| Kashinagar | 45 | NONE | — | NONE | India-WRIS only |
| Purushottampur | 34 | NONE | — | NONE | India-WRIS only |
| Gunupur | 28 | NONE | — | NONE | India-WRIS only |
| Jenapur | 28 | Brahmani 1991–2020 (partial) | Jenapur | ✅ HIGH (downloaded) | ✅ Done (2B) |
| **Jamshedpur** | **20** | **Subernarekha 1991–2020** | **Adityapur** | **HIGH (4.8 km, same river)** | **Download Adityapur** |
| Jamsholaghat | 18 | NONE (not in Subernarekha CKAN) | — | NONE | India-WRIS only |
| Rajghat | 11 | NONE | — | NONE | India-WRIS only |
| Rengali dam u/s | 1 | NONE | — | NONE | India-WRIS only |
| Akhuapada | 1 | Brahmani 1991–2020 | Akhuapada | ✅ HIGH (downloaded) | ✅ Done (2B) |
| Naraj (Mahanadi) | 1 | NONE | — | NONE | India-WRIS only |

---

## 5. Summary

| Count | Category |
|-------|----------|
| **2** | Stations already downloaded via CKAN (Akhuapada, Jenapur) |
| **1** | Strong CKAN match pending download (Adityapur ≈ Jamshedpur) |
| **11** | Stations with no CKAN match — require India-WRIS manual download |
| **0** | Mahanadi main-stem stations in CKAN |

**The NWDP CKAN Datastore is not a comprehensive archive of CWC daily gauge data.**  
It holds telemetry data from a few automated stations per basin, not the full historical record.


---

## 3. Confirmed CKAN Station Matches — Post-Download Analysis (2026-11-16/17)

### 3.1 Full CKAN Enumeration Results

The complete CKAN station enumeration (task-123) revealed far more stations than previously found:

| CKAN Resource | Stations Found |
|---|---|
| Subernarekha 1991–2020 | 21 stations (Adityapur, Jamshedpur, Jamsholaghat, Govindpur NH5, Rajghat, + 16 others) |
| Subernarekha 2021–2025 | 2 stations (Adityapur, Balimundali) |
| Brahmani 2021–2025 | 3 stations (Akhuapada, Altuma, **Anandpur**) |
| Discharge Odisha | 1 station (Champua_1) |

**Critical correction from Milestone 2B:** The earlier CKAN probe failed to find Anandpur, Jamshedpur, Jamsholaghat, Govindpur, and Rajghat because the resource filter at offset=0 did not scan all 177,696 rows. The full pagination enumeration recovers all stations.

### 3.2 Confirmed INDOFLOODS → CWC Matches

| INDOFLOODS Gauge | Station Name | CWC CKAN Station | River | Coord Distance | Confidence | Downloaded |
|---|---|---|---|---|---|---|
| gauge-308 | Jamshedpur | Jamshedpur | Subarnarekha | **0 m** (exact) | **CONFIRMED** | ✅ |
| gauge-727 | Jamsholaghat | Jamsholaghat | Subarnarekha | **0 m** (exact) | **CONFIRMED** | ✅ |
| gauge-707 | Govindapur (nh5) | Govindpur (NH5 Road Bridge) | Burhabalang | **0 m** (exact) | **CONFIRMED** | ✅ |
| gauge-731 | Rajghat | Rajghat | Subarnarekha | **0 m** (exact) | **CONFIRMED** | ✅ |
| gauge-739 | Anandapur | Anandpur | Baitarani | **~10 m** | **CONFIRMED** | ✅ |
| gauge-694 | Akhuapada | Akhuapada | Baitarani | **0 m** (exact) | CONFIRMED | ✅ |
| gauge-759 | Jenapur | Jenapur | Brahmani | n/a (prev downloaded) | CONFIRMED | ✅ |

**Note on gauge-308 name correction:** Adityapur (22.791°N 86.173°E) was downloaded as a proxy for Jamshedpur (22.816°N 86.216°E), 4.8 km apart on the same river. The CKAN resource also contains a station literally named **Jamshedpur** at the exact INDOFLOODS coordinates. Both were downloaded; Jamshedpur is the definitive match.

### 3.3 Download Results Summary

| Station | INDOFLOODS Events | CWC Obs Days | CWC Date Range | Events in Window | Valid Positives |
|---|---|---|---|---|---|
| Jamshedpur (gauge-308) | 20 | 674 | 2014-06-16 → 2020-12-31 | 1 | **0** (event on 2017-07-26, day D−1 not observed) |
| Jamsholaghat (gauge-727) | 18 | 418 | 2014-06-17 → 2020-03-18 | 1 | **1** (2019-10-25) |
| Govindpur NH5 (gauge-707) | 48 | 77 | 2014-06-16 → 2014-09-26 | 1 | **1** (2014-08-04) |
| Rajghat (gauge-731) | 11 | 77 | 2014-06-16 → 2014-09-26 | 0 | **0** |
| Anandpur 1991–2020 (gauge-739) | 78 | 673 | 2014-06-16 → 2020-12-31 | 5 | **3** (2014-07-20, 2014-08-04, 2014-08-09) |
| Anandpur 2021–2025 (gauge-739) | 78 | 1116 | 2021-01-01 → 2025-12-29 | 0 | **0** (post-event window) |
| Adityapur 1991–2020 (gauge-308) | 20 | 487 | 2019-06-12 → 2020-12-31 | 0 | **0** |
| Adityapur 2021–2025 (gauge-308) | 20 | 1365 | 2021-01-01 → 2025-12-30 | 0 | **0** |

### 3.4 Key Finding: CKAN Telemetry Start Date

**All CKAN Subernarekha 1991–2020 and Brahmani 1991–2020 records begin 2014-06-16**, not 1991. The resource name "1991–2020" refers to the authorised record span, but automated telemetry was not operational before ~2014. INDOFLOODS events before 2014 therefore cannot produce valid positives from CKAN alone.

For gauge-739 (Anandapur): 73 of 78 INDOFLOODS events occurred before 2014. Only 5 events fall in the CKAN window (2014–2020). Of those, 3 produce valid positives (2 events fell on days with no CWC reading).

### 3.5 Cross-Station Total

| Basin | Station Pool | Valid Positives | Defensible Negatives |
|---|---|---|---|
| Brahmani–Baitarani | Anandpur + Jenapur + Akhuapada | 3 + 1 + 0 = **4** | 659 + 669 + 78 = **1406** |
| Subarnarekha | Jamshedpur + Jamsholaghat + Govindpur + Rajghat + Adityapur | 0+1+1+0+0 = **2** | 674+414+73+77+487 = **1725** |
| **All CKAN stations combined** | — | **6** | **3131** |

> **Training verdict:** 6 valid positives from CKAN alone is insufficient for flood-onset classification. The fundamental bottleneck is that CKAN telemetry starts in 2014, while 85–90% of INDOFLOODS events predate this. India-WRIS manual download (which may carry pre-2014 records) or an alternative event database are required.
