import React from "react";

export default function ModuleCard({ title, description, status = "Under Development" }) {
  return (
    <article className="dn-card">
      <div className="dn-card-top">
        <h3 className="dn-card-title">{title}</h3>
        <span className="dn-badge">{status}</span>
      </div>
      <p className="dn-card-desc">{description}</p>
    </article>
  );
}
