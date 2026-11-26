import os
import numpy as np
import pandas as pd
import imdlib as imd
import geopandas as gpd
from shapely.geometry import box
from shapely.validation import explain_validity

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
OLD_IMD_ROOT = r"D:\DisasterNet-AI\data\raw\imd"
NEW_IMD_ROOT = os.path.join(BASE_DIR, "data", "raw", "imd")
CWC_DIR = os.path.join(BASE_DIR, "data", "raw", "cwc")
SHP_ZIP = os.path.join(BASE_DIR, "data", "raw", "indofloods", "catchments_shapefiles_indofloods.zip")

OUT_ALIGN = os.path.join(BASE_DIR, "reports", "data_research", "milestone_2g_catchment_alignment.csv")
OUT_DAILY_RAIN = os.path.join(BASE_DIR, "data", "processed", "milestone_2g_daily_catchment_rainfall.csv")

PRIMARY_COV_THRESHOLD = 95.0  # 95% valid catchment-area coverage threshold

STATIONS = [
    ("Anandpur", "INDOFLOODS-gauge-739", "cwc_wl_anandpur_baitarani_1991_2020.csv"),
    ("Jamsholaghat", "INDOFLOODS-gauge-727", "cwc_wl_jamsholaghat_subarnarekha_1991_2020.csv"),
    ("Jenapur", "INDOFLOODS-gauge-759", "cwc_wl_jenapur_1991_2020.csv"),
    ("Jamshedpur", "INDOFLOODS-gauge-308", "cwc_wl_jamshedpur_subarnarekha_1991_2020.csv"),
    ("Akhuapada", "INDOFLOODS-gauge-694", "cwc_wl_akhuapada_1991_2020.csv"),
    ("Rajghat", "INDOFLOODS-gauge-731", "cwc_wl_rajghat_subarnarekha_1991_2020.csv"),
]

YEAR_ROOTS = {
    2014: NEW_IMD_ROOT,
    2019: NEW_IMD_ROOT,
    2020: OLD_IMD_ROOT,
    2021: NEW_IMD_ROOT,
    2022: NEW_IMD_ROOT,
    2023: NEW_IMD_ROOT,
    2024: NEW_IMD_ROOT,
    2025: NEW_IMD_ROOT,
}

def main():
    os.makedirs(os.path.dirname(OUT_DAILY_RAIN), exist_ok=True)
    ds20 = imd.open_data("rain", 2020, 2020, "yearwise", OLD_IMD_ROOT).get_xarray()
    lats = ds20["lat"].values
    lons = ds20["lon"].values

    align_rows = []
    station_weights = {}  # station -> list of (li, lj, area_km2)
    station_nearest = {}  # station -> (li, lj)
    station_total_area = {}

    for station, gid, cwc_fn in STATIONS:
        cwc = pd.read_csv(os.path.join(CWC_DIR, cwc_fn), nrows=1)
        clat = float(cwc["Latitude"].iloc[0])
        clon = float(cwc["Longitude"].iloc[0])
        near_li = int(np.argmin(np.abs(lats - clat)))
        near_lj = int(np.argmin(np.abs(lons - clon)))
        station_nearest[station] = (near_li, near_lj)

        shp_inner = f"catchments_shapefiles_indofloods/{gid}.shp"
        gdf = gpd.read_file(f"zip://{SHP_ZIP}!{shp_inner}")
        orig_crs = str(gdf.crs)
        geom_orig = gdf.geometry.iloc[0]
        is_valid = bool(geom_orig.is_valid)
        val_msg = "Valid Geometry" if is_valid else explain_validity(geom_orig)

        # Transform to equal-area CRS EPSG:6933
        gdf_eq = gdf.to_crs(epsg=6933)
        poly_eq = gdf_eq.geometry.iloc[0]
        poly_area_km2 = float(poly_eq.area / 1e6)
        station_total_area[station] = poly_area_km2

        # Bounding box in geographic coords (EPSG:4326) to filter candidate IMD cells
        gdf_4326 = gdf.to_crs(epsg=4326) if (gdf.crs is not None and gdf.crs.to_epsg() != 4326) else gdf
        minx, miny, maxx, maxy = gdf_4326.geometry.iloc[0].bounds
        cand_lats = np.where((lats >= miny - 0.25) & (lats <= maxy + 0.25))[0]
        cand_lons = np.where((lons >= minx - 0.25) & (lons <= maxx + 0.25))[0]

        cell_polys = []
        cell_idx = []
        for li in cand_lats:
            for lj in cand_lons:
                cell_polys.append(box(float(lons[lj]) - 0.125, float(lats[li]) - 0.125, float(lons[lj]) + 0.125, float(lats[li]) + 0.125))
                cell_idx.append((int(li), int(lj)))

        cells_gdf = gpd.GeoDataFrame({"idx": cell_idx}, geometry=cell_polys, crs="EPSG:4326").to_crs(epsg=6933)
        inter_areas = cells_gdf.geometry.intersection(poly_eq).area / 1e6

        weights = []
        for (li, lj), a_km2 in zip(cell_idx, inter_areas):
            if a_km2 > 1e-6:
                weights.append((li, lj, float(a_km2)))

        station_weights[station] = weights
        covered_area_km2 = sum(w[2] for w in weights)
        cov_prop = 100.0 * covered_area_km2 / poly_area_km2

        align_rows.append({
            "station_label": station,
            "gauge_id": gid,
            "cwc_lat": round(clat, 5),
            "cwc_lon": round(clon, 5),
            "source_crs": orig_crs,
            "projected_crs": "EPSG:6933",
            "geometry_valid": is_valid,
            "validity_note": val_msg,
            "polygon_area_km2": round(poly_area_km2, 3),
            "imd_grid_covered_area_km2": round(covered_area_km2, 3),
            "imd_grid_area_coverage_pct": round(cov_prop, 4),
            "n_intersecting_cells": len(weights),
            "nearest_cell_lat": float(lats[near_li]),
            "nearest_cell_lon": float(lons[near_lj]),
        })

    align_df = pd.DataFrame(align_rows)
    align_df.to_csv(OUT_ALIGN, index=False)
    print("=== TASK B: CATCHMENT ALIGNMENT (EPSG:6933) ===")
    print(align_df.to_string(index=False))

    # Task C: Calculate daily catchment-weighted rainfall for all 8 IMD years
    daily_rows = []
    for y in sorted(YEAR_ROOTS.keys()):
        root = YEAR_ROOTS[y]
        ds = imd.open_data("rain", y, y, "yearwise", root).get_xarray()
        arr = ds["rain"].values
        times = pd.to_datetime(ds["time"].values)
        dates = [t.date().isoformat() for t in times]

        for station, gid, _ in STATIONS:
            weights = station_weights[station]
            total_area = station_total_area[station]
            n_total = len(weights)
            li_list = [w[0] for w in weights]
            lj_list = [w[1] for w in weights]
            area_vec = np.array([w[2] for w in weights], dtype=float)

            # Extract matrix (n_days, n_cells)
            mat = arr[:, li_list, lj_list]
            valid_mask = (~np.isnan(mat)) & (mat >= 0.0)

            nli, nlj = station_nearest[station]
            near_vec = arr[:, nli, nlj]

            for d_i, d_str in enumerate(dates):
                vm = valid_mask[d_i]
                n_val = int(vm.sum())
                n_mis = n_total - n_val
                val_area = float(area_vec[vm].sum())
                mis_area = float(total_area - val_area)
                val_pct = 100.0 * val_area / total_area

                if val_pct >= PRIMARY_COV_THRESHOLD and val_area > 0:
                    w_rain = round(float(np.dot(mat[d_i, vm], area_vec[vm]) / val_area), 4)
                else:
                    w_rain = np.nan

                nv = near_vec[d_i]
                near_rain = round(float(nv), 4) if (not np.isnan(nv) and nv >= 0.0) else np.nan

                daily_rows.append({
                    "station_label": station,
                    "gauge_id": gid,
                    "date": d_str,
                    "year": y,
                    "catchment_rain_mm": w_rain,
                    "nearest_cell_rain_mm": near_rain,
                    "valid_area_km2": round(val_area, 3),
                    "missing_area_km2": round(mis_area, 3),
                    "valid_area_pct": round(val_pct, 3),
                    "n_valid_cells": n_val,
                    "n_missing_cells": n_mis,
                    "n_total_cells": n_total,
                    "pass_80pct": val_pct >= 80.0,
                    "pass_90pct": val_pct >= 90.0,
                    "pass_95pct": val_pct >= 95.0,
                })

    daily_df = pd.DataFrame(daily_rows)
    daily_df.to_csv(OUT_DAILY_RAIN, index=False)
    print(f"\n=== TASK C: DAILY CATCHMENT RAINFALL ===")
    print(f"Wrote {len(daily_df)} rows to {OUT_DAILY_RAIN}")
    print(daily_df.groupby("station_label").agg(
        days=("date", "count"),
        min_valid_pct=("valid_area_pct", "min"),
        pass_95=("pass_95pct", "sum"),
        pass_90=("pass_90pct", "sum"),
        pass_80=("pass_80pct", "sum"),
        nan_rain=("catchment_rain_mm", lambda s: int(s.isna().sum())),
    ).to_string())

if __name__ == "__main__":
    main()
