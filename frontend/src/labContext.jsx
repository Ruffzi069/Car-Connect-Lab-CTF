import { createContext, useContext, useEffect, useMemo, useState } from "react";

const API = import.meta.env.VITE_API_BASE || "http://localhost:8000";
const LabContext = createContext(null);

export function LabProvider({ token, setToken, children }) {
  const [speed, setSpeed] = useState(72);
  const [climate, setClimate] = useState(21);
  const [serviceStatus, setServiceStatus] = useState({});
  const [output, setOutput] = useState("");
  const [telemetryId, setTelemetryId] = useState("VH-0420");
  const [broadcastResult, setBroadcastResult] = useState("");
  const [clock, setClock] = useState(new Date());
  const authHeaders = useMemo(() => ({ Authorization: `Bearer ${token}` }), [token]);

  useEffect(() => {
    fetch(`${API}/api/services/status`)
      .then((r) => r.json())
      .then((data) => setServiceStatus(data))
      .catch(() => setServiceStatus({ status: "unavailable" }));
  }, []);

  useEffect(() => {
    const t = setInterval(() => setClock(new Date()), 1000);
    return () => clearInterval(t);
  }, []);

  const value = {
    API,
    token,
    setToken,
    speed,
    setSpeed,
    climate,
    setClimate,
    serviceStatus,
    output,
    setOutput,
    telemetryId,
    setTelemetryId,
    broadcastResult,
    setBroadcastResult,
    authHeaders,
    clock
  };

  return <LabContext.Provider value={value}>{children}</LabContext.Provider>;
}

export function useLab() {
  const ctx = useContext(LabContext);
  if (!ctx) throw new Error("useLab must be used inside LabProvider");
  return ctx;
}
