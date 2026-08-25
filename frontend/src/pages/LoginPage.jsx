import { motion } from "framer-motion";
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

const API = import.meta.env.VITE_API_BASE || "http://localhost:8000";

export function LoginPage({ setToken }) {
  const navigate = useNavigate();
  const [vin, setVin] = useState("VH-0420");
  const [username, setUsername] = useState("alex.driver");
  const [password, setPassword] = useState("roadtrip");
  const [status, setStatus] = useState("");

  useEffect(() => {
    console.log("DEBUG: engineering docs still exposed in dev mode");
  }, []);

  const login = async (e) => {
    e.preventDefault();
    setStatus("Synchronizing vehicle identity...");
    const res = await fetch(`${API}/api/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ vin, username, password })
    });
    const data = await res.json();
    if (data.token) {
      localStorage.setItem("carconnect_token", data.token);
      setToken(data.token);
      navigate("/app/dashboard");
      return;
    }
    setStatus(data.detail || "Authentication failed");
  };

  return (
    <main className="min-h-screen flex items-center justify-center p-6">
      <div className="max-w-6xl w-full grid lg:grid-cols-2 gap-6">
        <motion.section initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} className="panel p-8">
          <h1 className="text-3xl font-semibold text-slate-100">Vehicle Synchronization</h1>
          <p className="mt-2 text-slate-400">Authenticate driver identity and boot infotainment runtime.</p>
          <form onSubmit={login} className="mt-6 space-y-3">
            <input className="field" value={vin} onChange={(e) => setVin(e.target.value)} />
            <input className="field" value={username} onChange={(e) => setUsername(e.target.value)} />
            <input className="field" value={password} onChange={(e) => setPassword(e.target.value)} />
            <button className="btn-primary">Connect Vehicle</button>
          </form>
          <p className="mt-4 text-sm text-slate-300">{status}</p>
          <p className="mt-6 text-xs text-slate-500">Powered by CarConnect OTA Platform v2.4-dev</p>
        </motion.section>
        <section className="panel p-8">
          <h2 className="text-lg font-semibold text-slate-100">Sync Diagnostics</h2>
          <div className="mt-4 grid gap-3">
            <div className="metric"><span>Vehicle Link</span><strong>Ready</strong></div>
            <div className="metric"><span>Identity Gateway</span><strong>Legacy Auth</strong></div>
            <div className="metric"><span>Engineering Channel</span><strong>Debug mode enabled</strong></div>
          </div>
        </section>
      </div>
    </main>
  );
}
