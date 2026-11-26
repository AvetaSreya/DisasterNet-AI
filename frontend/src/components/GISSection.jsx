import React, { useEffect, useMemo, useState } from "react";
import { fetchGisStations } from "../services/api";
import StationControls from "./StationControls";
import StationMap from "./StationMap";

export default function GISSection() {
  const [showConfirmed, setShowConfirmed] = useState(true);
  const [showProbable, setShowProbable] = useState(true);
  const [showPending, setShowPending] = useState(false);

  const [geoData, setGeoData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [selectedStation, setSelectedStation] = useState(null);

  useEffect(() => {
    let active = true;
    setLoading(true);
    fetchGisStations(showPending)
      .then((data) => {
        if (!active) return;
        setGeoData(data);
        setError(null);
        if (selectedStation) {
          const stillPresent = (data?.features || []).find(
            (f) => f.properties.station_id === selectedStation.station_id
          );
          if (!stillPresent) setSelectedStation(null);
        }
      })
      .catch((err) => {
        if (!active) return;
        setError(err.message);
        setGeoData(null);
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [showPending]);

  const displayedFeatures = useMemo(() => {
    const all = geoData?.features || [];
    return all.filter((f) => {
      const st = f?.properties?.verification_status;
      if (st === "confirmed") return showConfirmed;
      if (st === "probable") return showProbable;
      if (st === "pending") return showPending;
      return false;
    });
  }, [geoData, showConfirmed, showProbable, showPending]);

  return (
    <section className="dn-gis-section">
      <div className="dn-section-header">
        <h2>Geographic Information System — Monitoring Stations</h2>
        <span className="dn-section-sub">
          Explore registered station locations and their verification status. Pending candidates are
          displayed only when explicitly enabled.
        </span>
      </div>

      <StationControls
        showConfirmed={showConfirmed}
        onToggleConfirmed={setShowConfirmed}
        showProbable={showProbable}
        onToggleProbable={setShowProbable}
        showPending={showPending}
        onTogglePending={(checked) => {
          if (!checked && selectedStation?.verification_status === "pending") {
            setSelectedStation(null);
          }
          setShowPending(checked);
        }}
        displayedFeatures={displayedFeatures}
      />

      <div className="dn-gis-workspace">
        <StationMap
          features={displayedFeatures}
          loading={loading}
          error={error}
          selectedStationId={selectedStation?.station_id || null}
          onSelectStation={setSelectedStation}
        />

        {selectedStation && (
          <aside className="dn-station-detail" aria-label="Selected Station Details">
            <div className="dn-detail-header">
              <div>
                <h3>{selectedStation.station_name}</h3>
                <code>{selectedStation.station_id}</code>
              </div>
              <button
                type="button"
                className="dn-close-btn"
                onClick={() => setSelectedStation(null)}
                aria-label="Close station details"
              >
                Close
              </button>
            </div>

            {selectedStation.verification_status === "pending" && (
              <div className="dn-detail-warn dn-warn-pending">
                Candidate station — identity/telemetry association not yet verified.
              </div>
            )}
            {selectedStation.verification_status === "probable" && (
              <div className="dn-detail-warn dn-warn-probable">
                Probable station — additional identity verification is required.
              </div>
            )}

            <dl className="dn-detail-list">
              <div>
                <dt>River</dt>
                <dd>{selectedStation.river || "Not specified"}</dd>
              </div>
              <div>
                <dt>Basin</dt>
                <dd>{selectedStation.basin || "Not specified"}</dd>
              </div>
              <div>
                <dt>Eligibility Status</dt>
                <dd>
                  <span className={`dn-pill dn-pill-${selectedStation.verification_status}`}>
                    {selectedStation.verification_status}
                  </span>
                </dd>
              </div>
              <div>
                <dt>Registry Status</dt>
                <dd><code>{selectedStation.raw_registry_status}</code></dd>
              </div>
              <div>
                <dt>Coordinates (EPSG:4326)</dt>
                <dd>
                  {selectedStation.latitude}, {selectedStation.longitude}
                </dd>
              </div>
            </dl>
          </aside>
        )}
      </div>
    </section>
  );
}
