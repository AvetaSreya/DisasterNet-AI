import React from "react";
import ModuleCard from "../components/ModuleCard";
import DataManagementSection from "../components/DataManagementSection";
import GISSection from "../components/GISSection";
import { API_BASE_URL } from "../services/api";

const MODULES = [
  {
    title: "Data Management",
    description:
      "Read-only dataset catalog, bounded validation services, and monitoring station registry (Milestone 3B).",
    status: "Active (3B)",
  },
  {
    title: "GIS Vulnerability Assessment",
    description:
      "Interactive Leaflet station map with eligibility filtering active (Milestone 3C); exposure layers scheduled next.",
    status: "Active Map (3C)",
  },
  {
    title: "Flood Forecasting",
    description:
      "Experimental research baselines (Persistence, Residual RF-MAE, Residual Ridge) with station-specific warning thresholds.",
    status: "Under Development",
  },
  {
    title: "Evacuation Route Optimization",
    description:
      "Road-network graph routing and alternative path planning estimates for flood-affected corridors.",
    status: "Under Development",
  },
  {
    title: "Emergency Resource Management",
    description:
      "Emergency shelter records, medical facilities, relief inventory tracking, and basic allocation workflows.",
    status: "Under Development",
  },
  {
    title: "Disaster Monitoring Dashboard",
    description:
      "Unified map-based interface combining station monitoring, routes, resource availability, and data-freshness indicators.",
    status: "Under Development",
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
            Management System (Milestone 3C — Interactive GIS Map Integration).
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

      <GISSection />

      <DataManagementSection />

      <section className="dn-modules-section">
        <div className="dn-section-header">
          <h2>System Modules</h2>
          <span className="dn-section-sub">
            Module status across DisasterNet AI development milestones
          </span>
        </div>
        <div className="dn-grid">
          {MODULES.map((mod) => (
            <ModuleCard
              key={mod.title}
              title={mod.title}
              description={mod.description}
              status={mod.status}
            />
          ))}
        </div>
      </section>
    </div>
  );
}
