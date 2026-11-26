import os
import math
import zipfile
import numpy as np
import pandas as pd
import imdlib as imd
import geopandas as gpd
from shapely.geometry import box

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
CWC_DIR = os.path.join(BASE_DIR, "data", "raw", "cwc")
IMD_ROOT = r"D:\DisasterNet-AI\data\raw\imd"
SHP_ZIP = os.path.join(BASE_DIR, "data", "raw", "indofloods", "catchments_shapefiles_indofloods.zip")
OUT_CSV = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2e_station_rainfall_alignment.csv")

STATIONS = [
    ("Anandpur", "INDOFLOODS-gauge-739", "cwc_wl_anandpur_baitarani_1991_2020.csv"),
    ("Jamsholaghat", "INDOFLOODS-gauge-727", "cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv"),
    ("Jenapur", "INDOFLOODS-gauge-759", "cwc_wl_jenapur_1991_2020.csv"),
    ("Jamshedpur", "INDOFLOODS-gauge-308", "cwc_wl_jamshedpur_subarnarekha_1991_2020.csv"),
    ("Akhuapada", "INDOFLOODS-gauge-694", "cwc_wl_akhuapada_1991_2020.csv"),
    ("Rajghat", "INDOFLOODS-gauge-731", "cwc_wl_rajghat_subarnarekha_1991_2020.csv"),
]

def haversine_km(lat1, lon1, lat2, lon2):
    R = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))

def main():
    ds = imd.open_data("rain", 2020, 2020, "yearwise", IMD_ROOT).get_xarray()
    lats = ds["lat"].values
    lons = ds["lon"].values
    arr = ds["rain"].values  # (366, 129, 135)

    with zipfile.ZipFile(SHP_ZIP) as zf:
        zip_names = set(zf.namelist())

    rows = []
    for station, gid, fname in STATIONS:
        cwc = pd.read_csv(os.path.join(CWC_DIR, fname), nrows=1)
        clat = float(cwc["Latitude"].iloc[0])
        clon = float(cwc["Longitude"].iloc[0])

        inside_grid = (lats.min() - 0.125 <= clat <= lats.max() + 0.125) and (lons.min() - 0.125 <= clon <= lons.max() + 0.125)
        lat_idx = int(np.argmin(np.abs(lats - clat)))
        lon_idx = int(np.argmin(np.abs(lons - clon)))
        glat = float(lats[lat_idx])
        glon = float(lons[lon_idx])
        dist_km = haversine_km(clat, clon, glat, glon)

        # A. Nearest cell
        nearest_series = arr[:, lat_idx, lon_idx]
        nearest_valid_days = int(np.sum(~np.isnan(nearest_series) & (nearest_series >= 0)))
        nearest_ann_mm = float(np.nansum(nearest_series)) if nearest_valid_days > 0 else float("nan")

        # B. 3x3 local neighborhood
        nb_sub = arr[:, max(0, lat_idx - 1):min(len(lats), lat_idx + 2), max(0, lon_idx - 1):min(len(lons), lon_idx + 2)]
        cell_valid_counts = np.sum(~np.isnan(nb_sub) & (nb_sub >= 0), axis=0)
        n_valid_nb_cells = int(np.sum(cell_valid_counts >= 360))
        nb_daily_mean = np.nanmean(nb_sub, axis=(1, 2))
        nb_ann_mm = float(np.nansum(nb_daily_mean))

        # C. Catchment-area-weighted rainfall
        shp_inner = f"catchments_shapefiles_indofloods/{gid}.shp"
        has_poly = shp_inner in zip_names
        catchment_cells = 0
        catchment_area_km2 = float("nan")
        catchment_ann_mm = float("nan")
        corr_nearest_vs_catch = float("nan")

        if has_poly:
            gdf = gpd.read_file(f"zip://{SHP_ZIP}!{shp_inner}")
            if gdf.crs is not None and gdf.crs.to_epsg() != 4326:
                gdf = gdf.to_crs(epsg=4326)
            geom = gdf.geometry.iloc[0]
            # Approximate area in km2 using equal-area projection
            catchment_area_km2 = float(gdf.to_crs(epsg=6933).geometry.area.iloc[0] / 1e6)

            minx, miny, maxx, maxy = geom.bounds
            cand_lats = np.where((lats >= miny - 0.25) & (lats <= maxy + 0.25))[0]
            cand_lons = np.where((lons >= minx - 0.25) & (lons <= maxx + 0.25))[0]

            weights = []
            series_list = []
            for li in cand_lats:
                for lj in cand_lons:
                    cell_poly = box(float(lons[lj]) - 0.125, float(lats[li]) - 0.125, float(lons[lj]) + 0.125, float(lats[li]) + 0.125)
                    inter_area = geom.intersection(cell_poly).area
                    if inter_area > 0:
                        s = arr[:, li, lj]
                        if np.sum(~np.isnan(s) & (s >= 0)) >= 360:
                            weights.append(inter_area)
                            series_list.append(s)

            catchment_cells = len(weights)
            if catchment_cells > 0:
                w = np.array(weights) / np.sum(weights)
                mat = np.stack(series_list, axis=1)  # (366, k)
                c_series = mat @ w
                catchment_ann_mm = float(np.nansum(c_series))
                corr_nearest_vs_catch = float(np.corrcoef(nearest_series, c_series)[0, 1])

        rows.append({
            "station_label": station,
            "gauge_id": gid,
            "cwc_lat": round(clat, 5),
            "cwc_lon": round(clon, 5),
            "imd_grid_lat": glat,
            "imd_grid_lon": glon,
            "dist_to_cell_center_km": round(dist_km, 2),
            "inside_imd_grid": inside_grid,
            "nearest_cell_valid_2020_days": nearest_valid_days,
            "nearest_2020_ann_mm": round(nearest_ann_mm, 1),
            "nb_3x3_valid_cells": n_valid_nb_cells,
            "nb_3x3_2020_ann_mm": round(nb_ann_mm, 1),
            "has_catchment_polygon": has_poly,
            "catchment_area_km2": round(catchment_area_km2, 1) if not math.isnan(catchment_area_km2) else np.nan,
            "catchment_grid_cells": catchment_cells,
            "catchment_weighted_2020_ann_mm": round(catchment_ann_mm, 1) if not math.isnan(catchment_ann_mm) else np.nan,
            "corr_nearest_vs_catchment_2020": round(corr_nearest_vs_catch, 4) if not math.isnan(corr_nearest_vs_catch) else np.nan,
        })

    out_df = pd.DataFrame(rows)
    out_df.to_csv(OUT_CSV, index=False)
    print(out_df.to_string(index=False))

if __name__ == "__main__":
    main()
