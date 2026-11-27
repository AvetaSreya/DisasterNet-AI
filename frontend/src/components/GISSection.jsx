import React, { useEffect, useMemo, useState } from "react";
import { fetchCatchments, fetchGisStations } from "../services/api";
import ObservationPanel from "./ObservationPanel";
import StationControls from "./StationControls";
import StationMap from "./StationMap";

export default function GISSection() {
  const [showConfirmed, setShowConfirmed] = useState(true);
  const [showProbable, setShowProbable] = useState(true);
  const [showPending, setShowPending] = useState(false);
  const [showCatchments, setShowCatchments] = useState(true);

  const [geoData, setGeoData] = useState(null);
  const [catchmentData, setCatchmentData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [selectedStation, setSelectedStation] = useState(null);
  const [selectedCatchment, setSelectedCatchment] = useState(null);

  useEffect(() => {
    let active = true;
    fetchCatchments()
      .then((data) => {
        if (active) setCatchmentData(data);
      })
      .catch(() => {
        if (active) setCatchmentData(null);
      });
    return () => {
      active = false;
    };
  }, []);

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

  const displayedCatchments = useMemo(() => {
    if (!showCatchments) return [];
    const all = catchmentData?.features || [];
    return all.filter((f) => {
      const st = f?.properties?.eligibility_status;
      if (st === "confirmed") return showConfirmed;
      if (st === "probable") return showProbable;
      return false;
    });
  }, [catchmentData, showCatchments, showConfirmed, showProbable]);

  const handleSelectStation = (stationProps) => {
    setSelectedCatchment(null);
    setSelectedStation(stationProps);
  };

  const handleSelectCatchment = (catchmentProps) => {
    setSelectedStation(null);
    setSelectedCatchment(catchmentProps);
  };

  return (
    <section className="dn-gis-section">
      <div className="dn-section-header">
        <h2>Geographic Information System — Monitoring Stations &amp; Catchments</h2>
        <span className="dn-section-sub">
          Explore registered station locations, verified INDOFLOODS catchment boundaries, and
          historical daily water-level context. Pending candidates are displayed only when
          explicitly enabled.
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
        showCatchments={showCatchments}
        onToggleCatchments={(checked) => {
          if (!checked) setSelectedCatchment(null);
          setShowCatchments(checked);
        }}
        displayedFeatures={displayedFeatures}
        displayedCatchmentsCount={displayedCatchments.length}
      />

      <div className="dn-gis-workspace">
        <StationMap
          features={displayedFeatures}
          catchmentFeatures={displayedCatchments}
          showCatchments={showCatchments}
          loading={loading}
          error={error}
          selectedStationId={selectedStation?.station_id || null}
          selectedCatchmentId={selectedCatchment?.catchment_id || null}
          onSelectStation={handleSelectStation}
          onSelectCatchment={handleSelectCatchment}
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

            <ObservationPanel stationId={selectedStation.station_id} />
          </aside>
        )}

        {!selectedStation && selectedCatchment && (
          <aside className="dn-station-detail" aria-label="Selected Catchment Details">
            <div className="dn-detail-header">
              <div>
                <h3>{selectedCatchment.catchment_name || selectedCatchment.catchment_id}</h3>
                <code>{selectedCatchment.catchment_id}</code>
              </div>
              <button
                type="button"
                className="dn-close-btn"
                onClick={() => setSelectedCatchment(null)}
                aria-label="Close catchment details"
              >
                Close
              </button>
            </div>

            {selectedCatchment.eligibility_status === "probable" && (
              <div className="dn-detail-warn dn-warn-probable">
                Probable station catchment — additional station identity verification is required.
              </div>
            )}

            <dl className="dn-detail-list">
              <div>
                <dt>Associated Station</dt>
                <dd>
                  {selectedCatchment.station_name} (<code>{selectedCatchment.station_id}</code>)
                </dd>
              </div>
              <div>
                <dt>River / Basin</dt>
                <dd>
                  {selectedCatchment.river || "—"} / {selectedCatchment.basin || "—"}
                </dd>
              </div>
              <div>
                <dt>Eligibility / Confidence</dt>
                <dd>
                  <span className={`dn-pill dn-pill-${selectedCatchment.eligibility_status}`}>
                    {selectedCatchment.eligibility_status}
                  </span>{" "}
                  ({selectedCatchment.association_confidence})
                </dd>
              </div>
              <div>
                <dt>Drainage Area</dt>
                <dd>
                  {selectedCatchment.drainage_area_km2 != null
                    ? `${selectedCatchment.drainage_area_km2} km²`
                    : "Not specified"}
                </dd>
              </div>
              <div>
                <dt>Source &amp; CRS</dt>
                <dd>
                  {selectedCatchment.source} ({selectedCatchment.output_crs})
                </dd>
              </div>
            </dl>

            <button
              type="button"
              className="dn-view-station-btn"
              onClick={() => {
                const match = (geoData?.features || []).find(
                  (f) => f.properties.station_id === selectedCatchment.station_id
                );
                if (match) handleSelectStation(match.properties);
              }}
            >
              View Associated Station &amp; Observations
            </button>
          </aside>
        )}
      </div>
    </section>
  );
}
