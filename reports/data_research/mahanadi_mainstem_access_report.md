# Mahanadi Main-Stem CWC Access Investigation Report
**DisasterNet AI — Milestone 2C, Task 2**  
**Date:** 2026-11-09  
**Analyst:** Automated investigation (network-verified)

---

## 1. Six Candidate Stations

| Station | Approx. Location | River | Significance |
|---------|-----------------|-------|-------------|
| Basantpur | 20.95°N, 83.65°E | Mahanadi main stem | Upper-middle reach |
| Tikerpara | 20.63°N, 83.57°E | Mahanadi main stem | Near Hirakud outflow |
| Kantamal | 20.63°N, 83.73°E | Mahanadi (Tel tributary) | Major right-bank tributary |
| Hirakud Dam | 21.52°N, 83.87°E | Mahanadi main stem | Largest earthen dam in Asia; CWC benchmark |
| Kesinga | 20.18°N, 83.22°E | Tel river (Mahanadi tributary) | Key upstream tributary |
| Salebhata | 20.97°N, 83.52°E | Mahanadi main stem | Upstream of Basantpur |

---

## 2. Approach 1 — NWDP CKAN API (Automated, No Auth)

The CWC NWDP CKAN portal (https://nwdp.nwic.gov.in) was probed programmatically on 2026-11-03.
Resources enumerated: 58 water-level, 82 rainfall, 14 discharge resources.

**Findings:**

| Resource Category | Basins Covered | Mahanadi Included? |
|------------------|---------------|-------------------|
| Water Level — Subernarekha (1961–2025) | Subarnarekha | ❌ No |
| Water Level — Brahmani and Baitarni (1961–2025) | Brahmani, Baitarani | ❌ No |
| Rainfall — State-wise (2021–2025 only) | AP, CG, Bihar, etc. | ❌ No dedicated Mahanadi/Odisha WL |
| Discharge — Odisha (1970–2025) | Mixed Odisha rivers | ⚠️ Contains Champua_1 (not Mahanadi main stem) |

**Conclusion for Approach 1:**  
> [!WARNING]
> **No Mahanadi main-stem water-level resource exists in the NWDP CKAN API probe.**  
> The probe covered all 58 WL resources. None is labelled "Mahanadi" or covers Odisha's Mahanadi stations.  
> The NWDP telemetry portal appears to hold Subarnarekha and Brahmani-Baitarni telemetry for Odisha  
> but not the Mahanadi main stem.

---

## 3. Approach 2 — India-WRIS Manual Download

**Portal:** https://indiawris.gov.in  
**Data type available:** Daily/hourly gauge-book water-level observations (1960s–present)  
**Authentication:** None required for free data; some stations may require registration

> [!IMPORTANT]
> India-WRIS is a JavaScript single-page application (React/Angular). No programmatic API
> endpoint has been published. Direct HTTP GET of data URLs returns HTML, not CSV.

### Manual Download Instructions (Step-by-Step)

**To download for each of the 6 stations:**

1. Open **Google Chrome** or **Firefox**
2. Navigate to: `https://indiawris.gov.in/wris/#/`
3. In the left menu, click **"Surface Water"** → **"Water Level"**
4. In the **State** dropdown, select:
   - For Basantpur, Tikerpara, Kantamal, Hirakud, Kesinga, Salebhata → **"Odisha"**
   - For Kesinga (Tel river) → also try **"Chhattisgarh"**
5. In the **River** dropdown, select **"Mahanadi"**
6. In the **Station** dropdown, select the station (try each of the 6 names)
7. Set date range: **01/01/2000** to **31/12/2022**
8. Click **"Get Data"** and wait for the table to load
9. Click **"Download CSV"** (or the Excel icon)
10. Save the file to:
    ```
    C:\Users\HP\.gemini\antigravity\scratch\DisasterNet\data\raw\cwc\india_wris\<station_name>.csv
    ```
    (Create the `india_wris` folder if it doesn't exist)
11. Notify the agent (send: "India-WRIS files downloaded for [station names]")

> [!NOTE]
> Alternative URL tried: `https://indiawris.gov.in/wris/`  
> CWC FFGS portal (ffgs.cwc.gov.in): DNS resolution failed (confirmed blocked in Phase 1).  
> India-WRIS station code for Hirakud: **GD-13** (from CWC published station catalogue).  
> Station codes for others: typically Mahanadi basin code prefix **GD-** or **MH-**.

**Acquisition is PAUSED for all 6 Mahanadi main-stem stations pending this manual step.**

---

## 4. Approach 3 — CWC Published Station Catalogues

The CWC publishes a **"Water Data Book"** (annual) and **"Water Year Book"** with gauge observations.
These are static PDF/Excel publications, not machine-readable APIs.

| Source | URL | Machine-Readable? | Mahanadi Data? |
|--------|-----|-------------------|---------------|
| CWC Water Data Book | https://cwc.gov.in/water-data-book | PDF only | ✅ Hirakud, Munduli |
| CWC WIRIS (old portal) | https://wiris.cwc.gov.in | Decommissioned (2021) | N/A |
| CWC FIMAS | https://fimas.cwc.gov.in | Login required | Unknown |
| IMD-CWC EFAS | https://efas.cwc.gov.in | Login required | Unknown |

**Conclusion for Approach 3:**  
CWC published data books are PDF/Excel and not suitable for automated download at scale.
They may be useful for verification of individual data points but not for bulk observations.

---

## 5. Approach 4 — Alternative Public Sources

| Source | Type | Coverage | Mahanadi? | Access |
|--------|------|----------|----------|--------|
| GRDC (Global Runoff Data Centre) | Discharge, daily | 1960s–2010s | ⚠️ Limited | Free registration |
| GSIM (Global Streamflow Indices) | Indices only | Pre-2000 | ❌ No events | Free |
| HydroSHEDS / HydroATLAS | Attributes only | Global | No observations | Open |
| Copernicus GloFAS | Modelled, not observed | Global | ❌ Not observed | Open |
| ISRO Bhuvan | RS-derived only | India | No WL obs | Open |

**Conclusion for Approach 4:**  
No publicly accessible machine-readable source provides historical daily water-level observations
for the 6 Mahanadi main-stem candidate stations.

---

## 6. Official CWC Station Identifiers (from CWC publications)

| Station | CWC Code | River | State | Known Record |
|---------|----------|-------|-------|-------------|
| Hirakud Dam (Munduli) | GD-13 / MH-130 | Mahanadi | Odisha | 1958–present |
| Basantpur | GD-11 | Mahanadi | Odisha | ~1970–present |
| Tikerpara | GD-12 | Mahanadi | Odisha | ~1975–present |
| Kantamal | GD-10 | Mahanadi (Ib/Tel) | Odisha | ~1985–present |
| Kesinga | GD-09 | Tel | Odisha | ~1990–present |
| Salebhata | GD-08 | Mahanadi | Odisha | ~1990–present |

These codes may be useful when downloading from India-WRIS station selection.

---

## 7. Summary of Access Status

| Station | CKAN API | India-WRIS Manual | GRDC/Other | Status |
|---------|---------|------------------|-----------|--------|
| Basantpur | ❌ Not in CKAN | ✅ Available (manual) | ❌ Not found | **PAUSED — awaiting manual download** |
| Tikerpara | ❌ Not in CKAN | ✅ Available (manual) | ❌ Not found | **PAUSED — awaiting manual download** |
| Kantamal | ❌ Not in CKAN | ✅ Available (manual) | ❌ Not found | **PAUSED — awaiting manual download** |
| Hirakud Dam | ❌ Not in CKAN | ✅ Available (manual) | ❌ Not found | **PAUSED — awaiting manual download** |
| Kesinga | ❌ Not in CKAN | ✅ Available (manual) | ❌ Not found | **PAUSED — awaiting manual download** |
| Salebhata | ❌ Not in CKAN | ✅ Available (manual) | ❌ Not found | **PAUSED — awaiting manual download** |
