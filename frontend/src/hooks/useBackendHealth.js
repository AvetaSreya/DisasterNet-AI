import { useEffect, useState } from "react";
import { fetchHealthStatus } from "../services/api";

export function useBackendHealth() {
  const [status, setStatus] = useState("loading");
  const [details, setDetails] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    let active = true;
    fetchHealthStatus()
      .then((data) => {
        if (!active) return;
        setStatus("connected");
        setDetails(data);
        setError(null);
      })
      .catch((err) => {
        if (!active) return;
        setStatus("disconnected");
        setDetails(null);
        setError(err.message);
      });
    return () => {
      active = false;
    };
  }, []);

  return { status, details, error };
}
