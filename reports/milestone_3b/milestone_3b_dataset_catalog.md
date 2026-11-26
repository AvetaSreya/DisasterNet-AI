# Milestone 3B — Dataset Catalog

Implemented in `backend/app/data/catalog.py` (`DatasetCatalog`). Only explicitly registered relative paths are accessible (`10` registered entries: `6` approved for application read-only use, `4` raw research archives).

| `dataset_id` | Category | Format | Approved | Policy |
|---|---|---|---|---|
| `station_registry` | `metadata` | CSV | Yes | `READ_ONLY` |
| `daily_max_water_level` | `processed` | CSV | Yes | `READ_ONLY` |
| `regression_pairs` | `processed` | CSV | Yes | `READ_ONLY` |
| `daily_catchment_rainfall` | `processed` | CSV | Yes | `READ_ONLY` |
| `rainfall_features` | `processed` | CSV | Yes | `READ_ONLY` |
| `regression_pairs_with_rainfall` | `processed` | CSV | Yes | `READ_ONLY` |
| `indofloods_metadata` | `raw` | CSV | No | `READ_ONLY_ARCHIVE` |
| `indofloods_events` | `raw` | CSV | No | `READ_ONLY_ARCHIVE` |
| `cwc_stations_enumerated` | `raw` | CSV | No | `READ_ONLY_ARCHIVE` |
| `imd_rainfall_archive` | `raw` | GRD | No | `READ_ONLY_ARCHIVE` |
