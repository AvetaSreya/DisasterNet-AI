import math
from typing import Any, Dict, List, Optional
from app.data.catalog import DatasetCatalog
from app.data.loaders import DatasetLoadError, load_geojson_file

ELIGIBLE_CATCHMENT_STATUSES = frozenset({"confirmed", "probable"})


def _is_valid_lon_lat(coord: Any) -> bool:
    if not isinstance(coord, (list, tuple)) or len(coord) < 2:
        return False
    lon, lat = coord[0], coord[1]
    if not isinstance(lon, (int, float)) or not isinstance(lat, (int, float)):
        return False
    if math.isnan(lon) or math.isnan(lat) or math.isinf(lon) or math.isinf(lat):
        return False
    return -180.0 <= float(lon) <= 180.0 and -90.0 <= float(lat) <= 90.0


def _validate_polygon_rings(rings: Any) -> bool:
    if not isinstance(rings, list) or len(rings) == 0:
        return False
    for ring in rings:
        if not isinstance(ring, list) or len(ring) < 4:
            return False
        if not all(_is_valid_lon_lat(pt) for pt in ring):
            return False
    return True


def _validate_geometry(geometry: Any) -> bool:
    if not isinstance(geometry, dict):
        return False
    gtype = geometry.get("type")
    coords = geometry.get("coordinates")
    if gtype == "Polygon":
        return _validate_polygon_rings(coords)
    if gtype == "MultiPolygon":
        if not isinstance(coords, list) or len(coords) == 0:
            return False
        return all(_validate_polygon_rings(poly) for poly in coords)
    return False


class CatchmentService:
    """Read-only service for validated eligible station catchment boundaries."""

    def __init__(self, catalog: Optional[DatasetCatalog] = None):
        self._catalog = catalog or DatasetCatalog()

    def _load_validated_features(self) -> List[Dict[str, Any]]:
        path = self._catalog.resolve_path("eligible_catchments")
        raw = load_geojson_file(path)
        if raw.get("type") != "FeatureCollection" or not isinstance(raw.get("features"), list):
            raise DatasetLoadError("Catchments GeoJSON must be a FeatureCollection with a features list.")

        valid_features: List[Dict[str, Any]] = []
        for idx, feat in enumerate(raw["features"]):
            if not isinstance(feat, dict) or feat.get("type") != "Feature":
                raise DatasetLoadError(f"Invalid GeoJSON feature at index {idx}.")
            props = feat.get("properties")
            if not isinstance(props, dict):
                raise DatasetLoadError(f"Missing properties in catchment feature at index {idx}.")
            status = str(props.get("eligibility_status", "")).strip().lower()
            if status not in ELIGIBLE_CATCHMENT_STATUSES:
                # Never expose excluded or unverified pending catchments
                continue
            if not props.get("catchment_id") or not props.get("station_id"):
                raise DatasetLoadError(f"Catchment feature at index {idx} missing catchment_id or station_id.")
            if not _validate_geometry(feat.get("geometry")):
                raise DatasetLoadError(
                    f"Catchment '{props.get('catchment_id')}' has invalid or out-of-bounds geometry."
                )
            valid_features.append(feat)
        return valid_features

    def list_catchments(self) -> Dict[str, Any]:
        features = self._load_validated_features()
        confirmed = sum(1 for f in features if f["properties"]["eligibility_status"] == "confirmed")
        probable = sum(1 for f in features if f["properties"]["eligibility_status"] == "probable")
        return {
            "type": "FeatureCollection",
            "metadata": {
                "crs": "EPSG:4326",
                "source": "INDOFLOODS (catchments_shapefiles_indofloods.zip)",
                "total_catchments": len(features),
                "confirmed_count": confirmed,
                "probable_count": probable,
                "note": "Only verified confirmed and probable station catchments are included; pending and excluded stations have no exposed catchment boundaries.",
            },
            "features": features,
        }

    def get_catchment(self, catchment_id: str) -> Optional[Dict[str, Any]]:
        for feat in self._load_validated_features():
            if feat["properties"].get("catchment_id") == catchment_id:
                return feat
        return None

    def get_summary(self) -> Dict[str, Any]:
        features = self._load_validated_features()
        by_status: Dict[str, int] = {"confirmed": 0, "probable": 0}
        by_confidence: Dict[str, int] = {}
        items: List[Dict[str, Any]] = []
        for feat in features:
            p = feat["properties"]
            st = p["eligibility_status"]
            by_status[st] = by_status.get(st, 0) + 1
            conf = str(p.get("association_confidence", st))
            by_confidence[conf] = by_confidence.get(conf, 0) + 1
            items.append(
                {
                    "catchment_id": p["catchment_id"],
                    "catchment_name": p.get("catchment_name"),
                    "station_id": p["station_id"],
                    "station_name": p.get("station_name"),
                    "river": p.get("river"),
                    "basin": p.get("basin"),
                    "eligibility_status": st,
                    "association_confidence": conf,
                    "drainage_area_km2": p.get("drainage_area_km2"),
                    "geometry_valid": bool(p.get("geometry_valid", True)),
                }
            )
        return {
            "total_catchments": len(features),
            "by_eligibility_status": by_status,
            "by_association_confidence": by_confidence,
            "catchments": items,
        }
