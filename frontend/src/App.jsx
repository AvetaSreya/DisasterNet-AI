import React from "react";
import MainLayout from "./layouts/MainLayout";
import DashboardPage from "./pages/DashboardPage";
import { useBackendHealth } from "./hooks/useBackendHealth";
import "./App.css";

export default function App() {
  const { status, details, error } = useBackendHealth();

  return (
    <MainLayout backendStatus={status}>
      <DashboardPage
        backendStatus={status}
        healthDetails={details}
        healthError={error}
      />
    </MainLayout>
  );
}
