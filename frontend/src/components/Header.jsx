import React from "react";

export default function Header({ backendStatus }) {
  const statusLabel =
    backendStatus === "connected"
      ? "Connected"
      : backendStatus === "disconnected"
      ? "Disconnected"
      : "Loading";

  return (
    <header className="dn-header">
      <div className="dn-header-inner">
        <div className="dn-brand">
          <span className="dn-logo">DisasterNet AI</span>
          <span className="dn-subtitle">
            Dynamic Disaster Prediction, Evacuation Routing &amp; Emergency Resource Management
          </span>
        </div>
        <nav className="dn-nav" aria-label="Primary Navigation">
          <span className="dn-nav-item dn-nav-active">Overview</span>
          <span className="dn-nav-item dn-nav-disabled">Forecasting</span>
          <span className="dn-nav-item dn-nav-disabled">GIS &amp; Routing</span>
          <span className="dn-nav-item dn-nav-disabled">Resources</span>
          <span className={`dn-status-pill dn-status-${backendStatus}`}>
            API: {statusLabel}
          </span>
        </nav>
      </div>
    </header>
  );
}
