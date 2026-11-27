import React, { useEffect, useState } from "react";
import { fetchHistoricalObservations, fetchObservationSummary } from "../services/api";

export default function ObservationPanel({ stationId }) {
  const [summary, setSummary] = useState(null);
  const [obsData, setObsData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (!stationId) return;
    let active = true;
    setLoading(true);
    setError(null);

    Promise.all([
      fetchObservationSummary(stationId),
      fetchHistoricalObservations(stationId, { limit: 15 }),
    ])
      .then(([sumRes, obsRes]) => {
        if (!active) return;
        setSummary(sumRes);
        setObsData(obsRes);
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
  }, [stationId]);

  if (loading) {
    return (
      <div className="dn-obs-section">
        <h4>Historical Water-Level Context</h4>
        <p className="dn-obs-muted">Loading historical observations...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="dn-obs-section">
        <h4>Historical Water-Level Context</h4>
        <div className="dn-error-box">Unable to load observations: {error}</div>
      </div>
    );
  }

  if (!summary || !summary.available) {
    return (
      <div className="dn-obs-section">
        <h4>Historical Water-Level Context</h4>
        <div className="dn-detail-warn dn-warn-probable">
          {summary?.reason || "Historical CWC water-level series is unavailable for this station."}
        </div>
      </div>
    );
  }

  const stats = summary.water_level_stats_m || {};
  const thresh = summary.thresholds_m || {};
  const rows = obsData?.observations ? [...obsData.observations].reverse() : [];

  return (
    <div className="dn-obs-section">
      <h4>Historical Water-Level Context</h4>
      <p className="dn-obs-note">{summary.data_qualification}</p>

      <div className="dn-obs-metrics">
        <div className="dn-obs-metric">
          <span>Records</span>
          <strong>{summary.total_records} days</strong>
        </div>
        <div className="dn-obs-metric">
          <span>Date Range</span>
          <strong>
            {summary.date_range?.start} to {summary.date_range?.end}
          </strong>
        </div>
        <div className="dn-obs-metric">
          <span>Observed WL (m)</span>
          <strong>
            {stats.min} – {stats.max} (mean {stats.mean})
          </strong>
        </div>
        <div className="dn-obs-metric">
          <span>Warning / Danger (m)</span>
          <strong>
            {thresh.warning_level_m ?? "—"} / {thresh.danger_level_m ?? "—"}
          </strong>
        </div>
        <div className="dn-obs-metric">
          <span>Days &ge; Warning / Danger</span>
          <strong>
            {thresh.above_warning_days ?? 0} / {thresh.above_danger_days ?? 0}
          </strong>
        </div>
      </div>

      <p className="dn-obs-threshold-note">{thresh.threshold_scope}</p>

      {rows.length > 0 && (
        <div className="dn-obs-table-wrap">
          <table className="dn-obs-table">
            <thead>
              <tr>
                <th>Date</th>
                <th>Max WL (m)</th>
                <th>Cov %</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {rows.map((r) => (
                <tr key={r.date}>
                  <td>{r.date}</td>
                  <td>{r.daily_max_wl_m?.toFixed(2) ?? "—"}</td>
                  <td>{r.coverage_pct != null ? `${r.coverage_pct.toFixed(0)}%` : "—"}</td>
                  <td>
                    {r.above_danger ? (
                      <span className="dn-pill dn-pill-excluded">Above Danger</span>
                    ) : r.above_warning ? (
                      <span className="dn-pill dn-pill-pending">Above Warning</span>
                    ) : (
                      <span className="dn-pill dn-pill-confirmed">Normal</span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
