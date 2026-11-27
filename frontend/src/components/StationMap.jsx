import React, { useEffect, useState } from "react";
import { GeoJSON, MapContainer, Marker, Pane, TileLayer, Tooltip, useMap } from "react-leaflet";
import L from "leaflet";
import "leaflet/dist/leaflet.css";

function createStationIcon(status, isSelected) {
  const cfg =
    status === "confirmed"
      ? { cls: "dn-marker-confirmed", label: "C" }
      : status === "probable"
      ? { cls: "dn-marker-probable", label: "P" }
      : { cls: "dn-marker-pending", label: "?" };

  const selectedCls = isSelected ? " dn-marker-selected" : "";
  return L.divIcon({
    className: "dn-div-icon-wrapper",
    html: `<span class="dn-marker ${cfg.cls}${selectedCls}">${cfg.label}</span>`,
    iconSize: [28, 28],
    iconAnchor: [14, 14],
  });
}

function FitBounds({ features }) {
  const map = useMap();

  useEffect(() => {
    if (!features || features.length === 0) return;
    const coords = features
      .map((f) => f?.geometry?.coordinates)
      .filter((c) => Array.isArray(c) && c.length === 2)
      .map(([lon, lat]) => [lat, lon]);
    if (coords.length === 0) return;
    const bounds = L.latLngBounds(coords);
    map.fitBounds(bounds, { padding: [45, 45], maxZoom: 10 });
  }, [features, map]);

  return null;
}

export default function StationMap({
  features,
  catchmentFeatures = [],
  showCatchments = true,
  loading,
  error,
  selectedStationId,
  selectedCatchmentId,
  onSelectStation,
  onSelectCatchment,
}) {
  const [tileError, setTileError] = useState(false);

  if (loading && (!features || features.length === 0)) {
    return (
      <div className="dn-map-state" role="status">
        Loading GIS station coordinates from backend...
      </div>
    );
  }

  if (error) {
    return (
      <div className="dn-error-box" role="alert">
        Unable to load GIS station map: {error}
      </div>
    );
  }

  if (!features || features.length === 0) {
    return (
      <div className="dn-map-state">
        No eligible stations match the selected filters. Enable a station category above to display
        markers.
      </div>
    );
  }

  const firstCoord = features[0].geometry.coordinates;
  const initialCenter = [firstCoord[1], firstCoord[0]];

  return (
    <div className="dn-map-container-wrap">
      {tileError && (
        <div className="dn-tile-warning" role="status">
          OpenStreetMap base tiles could not be loaded (offline or network restricted). Station
          markers remain positioned from backend GeoJSON coordinates.
        </div>
      )}

      <div className="dn-leaflet-box">
        <MapContainer
          center={initialCenter}
          zoom={7}
          scrollWheelZoom={true}
          className="dn-leaflet-map"
        >
          <TileLayer
            attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
            eventHandlers={{
              tileerror: () => setTileError(true),
            }}
          />
          <FitBounds features={features} />

          {showCatchments && catchmentFeatures.length > 0 && (
            <Pane name="catchments" style={{ zIndex: 350 }}>
              <GeoJSON
                key={`catchments-${catchmentFeatures.length}-${selectedCatchmentId || "none"}`}
                data={{ type: "FeatureCollection", features: catchmentFeatures }}
                style={(feature) => {
                  const p = feature?.properties || {};
                  const isSel = p.catchment_id === selectedCatchmentId;
                  const isProbable = p.eligibility_status === "probable";
                  return {
                    color: isSel ? "#0f172a" : isProbable ? "#2563eb" : "#059669",
                    weight: isSel ? 3 : 2,
                    dashArray: isProbable ? "6 4" : undefined,
                    fillColor: isProbable ? "#3b82f6" : "#10b981",
                    fillOpacity: isSel ? 0.32 : 0.16,
                  };
                }}
                onEachFeature={(feature, layer) => {
                  const p = feature?.properties || {};
                  const area =
                    p.drainage_area_km2 != null ? `${p.drainage_area_km2} km²` : "Area N/A";
                  layer.bindTooltip(
                    `<strong>${p.catchment_name || p.catchment_id}</strong><br/>${p.eligibility_status} · ${area}`,
                    { sticky: true }
                  );
                  layer.on({
                    click: () => {
                      if (onSelectCatchment) onSelectCatchment(p);
                    },
                  });
                }}
              />
            </Pane>
          )}

          {features.map((feat) => {
            const [lon, lat] = feat.geometry.coordinates;
            const props = feat.properties;
            const isSelected = props.station_id === selectedStationId;
            return (
              <Marker
                key={props.station_id}
                position={[lat, lon]}
                icon={createStationIcon(props.verification_status, isSelected)}
                eventHandlers={{
                  click: () => onSelectStation(props),
                }}
              >
                <Tooltip direction="top" offset={[0, -10]}>
                  <strong>{props.station_name}</strong> ({props.verification_status})
                </Tooltip>
              </Marker>
            );
          })}
        </MapContainer>
      </div>

      <div className="dn-map-legend" aria-label="Map Marker Legend">
        <span className="dn-legend-item">
          <span className="dn-marker dn-marker-confirmed dn-legend-dot">C</span>
          Confirmed monitoring station
        </span>
        <span className="dn-legend-item">
          <span className="dn-marker dn-marker-probable dn-legend-dot">P</span>
          Probable station (verification required)
        </span>
        <span className="dn-legend-item">
          <span className="dn-marker dn-marker-pending dn-legend-dot">?</span>
          Pending candidate (unverified telemetry)
        </span>
        <span className="dn-legend-item">
          <span className="dn-legend-poly dn-legend-poly-confirmed" />
          Confirmed catchment boundary
        </span>
        <span className="dn-legend-item">
          <span className="dn-legend-poly dn-legend-poly-probable" />
          Probable catchment boundary
        </span>
      </div>
    </div>
  );
}
