# Milestone 3B — API Documentation (`/api/v1`)

All endpoints verified live (`HTTP 200`) under `uvicorn app.main:app`:

- `GET /api/v1/health` -> `200` (`69` bytes)
- `GET /api/v1/datasets` -> `200` (`4,656` bytes; returns `total_datasets=10`, `available_datasets=10`, `approved_datasets=6`, plus metadata list)
- `GET /api/v1/datasets/{dataset_id}` -> `200` (`404` on unknown ID)
- `GET /api/v1/datasets/{dataset_id}/status` -> `200` (local availability + schema validation report; `404` on unknown ID)
- `GET /api/v1/stations` -> `200` (`9,650` bytes; optional `basin`, `river`, `status`, `search` query filters)
- `GET /api/v1/stations/{station_id}` -> `200` (`404` on unknown station ID)
- `GET /api/v1/gis/stations` -> `200` (`4,162` bytes; GeoJSON `FeatureCollection` with `included_count=9`, `excluded_count=10`)
- `GET /api/v1/gis/stations/summary` -> `200` (`1,396` bytes; coordinate & verification status counts)
