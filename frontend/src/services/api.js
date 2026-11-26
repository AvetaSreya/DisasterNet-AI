const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

async function getJson(path) {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    method: "GET",
    headers: { Accept: "application/json" },
  });
  if (!response.ok) {
    throw new Error(`HTTP ${response.status}`);
  }
  return response.json();
}

export function fetchHealthStatus() {
  return getJson("/api/v1/health");
}

export function fetchDatasets() {
  return getJson("/api/v1/datasets");
}

export function fetchStations() {
  return getJson("/api/v1/stations");
}

export function fetchGisStations(includePending = false) {
  const query = includePending ? "?include_pending=true" : "";
  return getJson(`/api/v1/gis/stations${query}`);
}

export function fetchGisSummary(includePending = false) {
  const query = includePending ? "?include_pending=true" : "";
  return getJson(`/api/v1/gis/stations/summary${query}`);
}

export { API_BASE_URL };
