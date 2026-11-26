# Milestone 3B — GeoJSON Station Layer Report

- **Implementation:** `backend/app/gis/geojson.py` (`build_stations_feature_collection`) and `backend/app/gis/spatial_validation.py` (`build_gis_summary`).
- **Format:** RFC 7946 `FeatureCollection`, `[longitude, latitude]` coordinate order (`EPSG:4326`).
- **Actual Output on `station_registry.csv`:**
  - **Included Features (`9`):** `2` `confirmed` (`Akhuapada`, `Jenapur`), `1` `probable` (`Munduli-Naraj`), `6` `pending` (Mahanadi main-stem/Tel candidates).
  - **Excluded Features (`10`):** All `10` `EXCLUDED` stations are omitted from `features` and explicitly documented with their `exclusion_reason` in `metadata.excluded_stations`.
