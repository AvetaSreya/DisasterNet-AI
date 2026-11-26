import React from "react";
import ModuleCard from "../components/ModuleCard";
import { API_BASE_URL } from "../services/api";

const MODULES = [
  {
    title: "Flood Forecasting",
    description:
      "Experimental research baselines (Persistence, Residual RF-MAE, Residual Ridge) with station-specific warning thresholds and uncertainty banners.",
  },
  {
    title: "GIS Vulnerability Assessment",
    description:
      "Study-area hydrological layers, gauge catchments, river networks, and administrative boundary exposure mapping.",
  },
  {
    title: "Evacuation Route Optimization",
    description:
      "Road-network graph routing and alternative path planning estimates for flood-affected corridors.",
  },
  {
    title: "Emergency Resource Management",
    description:
      "Emergency shelter records, medical facilities, relief inventory tracking, and basic allocation workflows.",
  },
  {
    title: "Data Management",
    description:
      "CWC water-level telemetry, IMD gridded rainfall, INDOFLOODS metadata, and dataset version tracking.",
  },
  {
    title: "Disaster Monitoring Dashboard",
    description:
      "Unified map-based interface combining station monitoring, routes, resource availability, and data-freshness indicators.",
  },
];

export default function DashboardPage({ backendStatus, healthDetails, healthError }) {
  const statusText =
    backendStatus === "connected"
      ? `Connected (${healthDetails?.application || "DisasterNet AI"} v${healthDetails?.version || "1.0.0"})`
      : backendStatus === "disconnected"
      ? `Disconnected (${healthError || "Backend unreachable"})`
      : "Checking backend health...";

  return (
    <div className="dn-dashboard">
      <section className="dn-hero">
        <div className="dn-hero-text">
          <h1>DisasterNet AI</h1>
          <p className="dn-lead">
            An AI-Driven Dynamic Disaster Prediction, Evacuation Routing, and Emergency Resource
            Management System. Application foundation shell (Milestone 3A).
          </p>
        </div>
        <div className={`dn-status-box dn-status-box-${backendStatus}`}>
          <div className="dn-status-heading">System Status</div>
          <div className="dn-status-value">{statusText}</div>
          <div className="dn-status-endpoint">
            Health endpoint: <code>{API_BASE_URL}/api/v1/health</code>
          </div>
        </div>
      </section>

      <section className="dn-modules-section">
        <div className="dn-section-header">
          <h2>System Modules</h2>
          <span className="dn-section-sub">
            Core modules scheduled for Milestone 3 implementation — placeholder shell only
          </span>
        </div>
        <div className="dn-grid">
          {MODULES.map((mod) => (
            <ModuleCard
              key={mod.title}
              title={mod.title}
              description={mod.description}
              status="Under Development"
            />
          ))}
        </div>
      </section>
    </div>
  );
}
