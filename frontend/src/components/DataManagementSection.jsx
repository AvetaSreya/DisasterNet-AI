import React, { useEffect, useState } from "react";
import { fetchDatasets, fetchGisSummary, fetchStations } from "../services/api";

export default function DataManagementSection() {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [datasetsInfo, setDatasetsInfo] = useState(null);
  const [stationsInfo, setStationsInfo] = useState(null);
  const [gisSummary, setGisSummary] = useState(null);

  useEffect(() => {
    let active = true;
    Promise.all([fetchDatasets(), fetchStations(), fetchGisSummary()])
      .then(([ds, st, sum]) => {
        if (!active) return;
        setDatasetsInfo(ds);
        setStationsInfo(st);
        setGisSummary(sum);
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
        <h2>Data Management &amp; Station Registry</h2>
        <p className="dn-section-sub">Loading registered datasets and station metadata...</p>
      </section>
    );
  }

  if (error) {
    return (
      <section className="dn-data-section">
        <h2>Data Management &amp; Station Registry</h2>
        <div className="dn-error-box">Unable to load data management APIs: {error}</div>
      </section>
    );
  }

  const stations = stationsInfo?.stations || [];
  const validationOk = stationsInfo?.validation?.valid;

  return (
    <section className="dn-data-section">
      <div className="dn-section-header">
        <h2>Data Management &amp; Station Registry</h2>
        <span className="dn-section-sub">
          Live read-only metadata from FastAPI (Milestone 3B/3C) — research datasets only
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
