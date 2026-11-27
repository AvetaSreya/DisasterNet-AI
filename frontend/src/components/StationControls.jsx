import React from "react";

export default function StationControls({
  showConfirmed,
  onToggleConfirmed,
  showProbable,
  onToggleProbable,
  showPending,
  onTogglePending,
  showCatchments,
  onToggleCatchments,
  displayedFeatures,
  displayedCatchmentsCount,
}) {
  const counts = displayedFeatures.reduce(
    (acc, feat) => {
      const st = feat?.properties?.verification_status;
      if (st === "confirmed") acc.confirmed += 1;
      else if (st === "probable") acc.probable += 1;
      else if (st === "pending") acc.pending += 1;
      return acc;
    },
    { confirmed: 0, probable: 0, pending: 0 }
  );

  return (
    <div className="dn-gis-controls">
      <div className="dn-filter-group" role="group" aria-label="Station Eligibility Filters">
        <label className="dn-checkbox-label">
          <input
            type="checkbox"
            checked={showConfirmed}
            onChange={(e) => onToggleConfirmed(e.target.checked)}
          />
          <span>Show confirmed stations</span>
        </label>

        <label className="dn-checkbox-label">
          <input
            type="checkbox"
            checked={showProbable}
            onChange={(e) => onToggleProbable(e.target.checked)}
          />
          <span>Show probable stations</span>
        </label>

        <label className="dn-checkbox-label dn-checkbox-pending">
          <input
            type="checkbox"
            checked={showPending}
            onChange={(e) => onTogglePending(e.target.checked)}
          />
          <span>Show pending candidate stations</span>
        </label>

        <label className="dn-checkbox-label">
          <input
            type="checkbox"
            checked={showCatchments}
            onChange={(e) => onToggleCatchments(e.target.checked)}
          />
          <span>Show catchment boundaries</span>
        </label>
      </div>

      <p className="dn-gis-disclaimer">
        Research visualization only: displays verified monitoring stations, INDOFLOODS catchment
        boundaries, and historical observed water levels. Not an operational flood forecast or risk
        score. Pending candidate stations have unverified identity or telemetry association.
      </p>

      <div className="dn-gis-summary-bar" aria-label="Displayed Station Summary">
        <span className="dn-sum-item">
          Displayed: <strong>{displayedFeatures.length}</strong>
        </span>
        <span className="dn-sum-item">
          Confirmed: <strong>{counts.confirmed}</strong>
        </span>
        <span className="dn-sum-item">
          Probable: <strong>{counts.probable}</strong>
        </span>
        <span className="dn-sum-item">
          Pending candidates: <strong>{counts.pending}</strong>
        </span>
        <span className="dn-sum-item">
          Catchments: <strong>{displayedCatchmentsCount}</strong>
        </span>
      </div>
    </div>
  );
}
