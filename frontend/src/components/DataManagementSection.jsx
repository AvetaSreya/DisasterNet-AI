import React, { useEffect, useState } from "react";
import { fetchDatasets, fetchGisStations, fetchGisSummary, fetchStations } from "../services/api";

export default function DataManagementSection() {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [datasetsInfo, setDatasetsInfo] = useState(null);
  const [stationsInfo, setStationsInfo] = useState(null);
  const [gisSummary, setGisSummary] = useState(null);
  const [gisGeo, setGisGeo] = useState(null);

  useEffect(() => {
    let active = true;
    Promise.all([fetchDatasets(), fetchStations(), fetchGisSummary(), fetchGisStations()])
      .then(([ds, st, sum, geo]) => {
        if (!active) return;
        setDatasetsInfo(ds);
        setStationsInfo(st);
        setGisSummary(sum);
        setGisGeo(geo);
        setError(null);
      })
      .catch((err) => {
        if (!active) return;
        setError(err.message);
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, []);

  if (loading) {
    return (
      <section className="dn-data-section">
        <h2>Data Management &amp; GIS Foundation</h2>
        <p className="dn-section-sub">Loading registered datasets and station metadata...</p>
      </section>
    );
  }

  if (error) {
    return (
      <section className="dn-data-section">
        <h2>Data Management &amp; GIS Foundation</h2>
        <div className="dn-error-box">Unable to load data management APIs: {error}</div>
      </section>
    );
  }

  const stations = stationsInfo?.stations || [];
  const validationOk = stationsInfo?.validation?.valid;

  return (
    <section className="dn-data-section">
      <div className="dn-section-header">
        <h2>Data Management &amp; GIS Foundation</h2>
        <span className="dn-section-sub">
          Live read-only metadata from FastAPI (Milestone 3B) — research datasets only
        </span>
      </div>

      <div className="dn-kpi-grid">
        <div className="dn-kpi-card">
          <div className="dn-kpi-label">Registered Datasets</div>
          <div className="dn-kpi-val">{datasetsInfo?.total_datasets ?? 0}</div>
        </div>
        <div className="dn-kpi-card">
          <div className="dn-kpi-label">Available Locally</div>
          <div className="dn-kpi-val">{datasetsInfo?.available_datasets ?? 0}</div>
        </div>
        <div className="dn-kpi-card">
          <div className="dn-kpi-label">Monitoring Stations</div>
          <div className="dn-kpi-val">{gisSummary?.total_registered_stations ?? 0}</div>
        </div>
        <div className="dn-kpi-card">
          <div className="dn-kpi-label">Valid Coordinates</div>
          <div className="dn-kpi-val">{gisSummary?.stations_with_valid_coordinates ?? 0}</div>
        </div>
        <div className="dn-kpi-card">
          <div className="dn-kpi-label">Registry Validation</div>
          <div className="dn-kpi-val">{validationOk ? "VALID" : "INVALID"}</div>
        </div>
      </div>

      <div className="dn-map-placeholder">
        <h3>GIS Station Map Placeholder (EPSG:4326)</h3>
        <p>
          GeoJSON FeatureCollection ready: <strong>{gisGeo?.metadata?.included_count ?? 0}</strong> stations
          included on map, <strong>{gisGeo?.metadata?.excluded_count ?? 0}</strong> excluded
          (non-Mahanadi/excluded registry status). Interactive Leaflet station visualization will be
          integrated in the next frontend milestone.
        </p>
      </div>

      <div className="dn-table-wrap">
        <table className="dn-table">
          <thead>
            <tr>
              <th>Station ID</th>
              <th>Name</th>
              <th>River / Basin</th>
              <th>Verification Status</th>
              <th>Coordinates (EPSG:4326)</th>
            </tr>
          </thead>
          <tbody>
            {stations.map((st) => (
              <tr key={st.station_id}>
                <td><code>{st.station_id}</code></td>
                <td>{st.station_name}</td>
                <td>{st.river} / {st.basin}</td>
                <td><span className={`dn-pill dn-pill-${st.verification_status}`}>{st.verification_status}</span></td>
                <td>
                  {st.coordinate_valid
                    ? `${st.latitude}, ${st.longitude}`
                    : `Invalid (${st.coordinate_error})`}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
