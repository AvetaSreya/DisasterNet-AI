# Milestone 3B — Data Management Design

- **`backend/app/data/catalog.py`:** Registry of allowed relative paths, local availability checks, and byte sizes without exposing internal server filesystem paths to API clients.
- **`backend/app/data/loaders.py`:** Bounded read-only CSV (`load_csv_rows` with `limit`/`offset`, UTF-8-BOM support, malformed row detection, required-column checks), JSON, and GeoJSON loaders.
- **`backend/app/data/validators.py`:** Separates `warnings` (e.g., missing optional numeric cells) from critical `errors` (zero rows, missing required columns, duplicate IDs, unparseable dates, non-numeric coordinates).
- **`backend/app/data/registry.py`:** Read-only `StationRegistryService` supporting filtering (`basin`, `river`, `status`, `search`) and verified ID lookup.
