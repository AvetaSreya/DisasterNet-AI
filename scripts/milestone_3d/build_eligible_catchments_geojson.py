import os
import json
import zipfile
import pandas as pd
import geopandas as gpd
from shapely import make_valid

BASE_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\DisasterNet"
SHP_ZIP = os.path.join(BASE_DIR, "data", "raw", "indofloods", "catchments_shapefiles_indofloods.zip")
CHAR_CSV = os.path.join(BASE_DIR, "data", "raw", "indofloods", "catchment_characteristics_indofloods.csv")
REG_CSV = os.path.join(BASE_DIR, "data", "interim", "station_registry.csv")
OUT_GEOJSON = os.path.join(BASE_DIR, "data", "application", "eligible_catchments.geojson")

STATUS_MAP = {
    "WATERSHED_ADJACENT_CWC_CONFIRMED": ("confirmed", "confirmed"),
    "INDOFLOODS_1EVENT_ONLY": ("probable", "probable"),
}

def main():
    os.makedirs(os.path.dirname(OUT_GEOJSON), exist_ok=True)
    reg = pd.read_csv(REG_CSV)
    chars = pd.read_csv(CHAR_CSV).set_index("GaugeID")

    with zipfile.ZipFile(SHP_ZIP) as z:
        shp_set = set(z.namelist())

    features = []
    for _, r in reg.iterrows():
        raw_status = str(r["registry_status"]).strip()
        if raw_status not in STATUS_MAP:
            continue
        elig_status, conf = STATUS_MAP[raw_status]
        gid = str(r["indofloods_gauge_id"]).strip()
        shp_inner = f"catchments_shapefiles_indofloods/{gid}.shp"
        if shp_inner not in shp_set:
            continue

        gdf = gpd.read_file(f"zip://{SHP_ZIP}!{shp_inner}")
        src_crs = str(gdf.crs)
        if gdf.crs is not None and gdf.crs.to_epsg() != 4326:
            gdf = gdf.to_crs(epsg=4326)
        geom = gdf.geometry.iloc[0]
        if geom is None or geom.is_empty:
            raise ValueError(f"Empty geometry for {gid}")
        repaired = False
        if not geom.is_valid:
            geom = make_valid(geom)
            repaired = True
        is_valid = bool(geom is not None and not geom.is_empty and geom.is_valid)
        if not is_valid:
            raise ValueError(f"Invalid geometry for {gid} even after make_valid")

        # Simplify slightly (0.002 deg ~ 200m) for responsive web rendering while preserving shape
        geom_simpl = geom.simplify(0.002, preserve_topology=True)
        if not geom_simpl.is_valid:
            geom_simpl = make_valid(geom_simpl)
            repaired = True
        area_km2 = float(chars.loc[gid, "Drainage Area"]) if gid in chars.index else None

        features.append({
            "type": "Feature",
            "id": gid,
            "geometry": json.loads(gpd.GeoSeries([geom_simpl]).to_json())["features"][0]["geometry"],
            "properties": {
                "catchment_id": gid,
                "catchment_name": f"{r['station_name']} Catchment ({r['river_name']})",
                "station_id": str(r["internal_station_id"]).strip(),
                "station_name": str(r["station_name"]).strip(),
                "river": str(r["river_name"]).strip(),
                "basin": str(r["basin_name"]).strip(),
                "association_method": "indofloods_gauge_id_and_registry_metadata",
                "association_confidence": conf,
                "eligibility_status": elig_status,
                "source": "INDOFLOODS (catchments_shapefiles_indofloods.zip)",
                "source_crs": src_crs,
                "output_crs": "EPSG:4326",
                "geometry_valid": is_valid,
                "geometry_repaired": repaired,
                "drainage_area_km2": round(area_km2, 2) if area_km2 is not None else None,
            },
        })

    fc = {
        "type": "FeatureCollection",
        "metadata": {
            "crs": "EPSG:4326",
            "source": "INDOFLOODS (derived via scripts/milestone_3d/build_eligible_catchments_geojson.py)",
            "total_catchments": len(features),
        },
        "features": features,
    }
    with open(OUT_GEOJSON, "w", encoding="utf-8") as f:
        json.dump(fc, f)
    print(f"Wrote {len(features)} catchment polygons to {OUT_GEOJSON} ({os.path.getsize(OUT_GEOJSON)} bytes)")

if __name__ == "__main__":
    main()
