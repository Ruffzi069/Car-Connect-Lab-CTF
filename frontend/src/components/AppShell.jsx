import { motion } from "framer-motion";
import { Link, Outlet, useLocation, useNavigate } from "react-router-dom";
import { useState } from "react";

import { useLab } from "../labContext";

const links = [
  { to: "/app/dashboard", label: "Dashboard", icon: "◉" },
  { to: "/app/fleet", label: "Fleet", icon: "▦" },
  { to: "/app/ota", label: "OTA", icon: "⬒" },
  { to: "/app/telemetry", label: "Telemetry", icon: "⌁" },
  { to: "/app/driver", label: "Driver", icon: "◌" },
  { to: "/app/admin", label: "Admin", icon: "⛨" },
  { to: "/app/graphql", label: "GraphQL", icon: "⎔" },
  { to: "/app/v2x", label: "V2X", icon: "◎" },
  { to: "/app/final-broadcast", label: "Final", icon: "⚠" }
];

export function Card({ title, subtitle, children }) {
  return (
    <section className="panel">
      <h3 className="text-base font-semibold text-slate-100">{title}</h3>
      {subtitle && <p className="text-xs text-slate-400 mt-1 mb-4">{subtitle}</p>}
      {children}
    </section>
  );
}

export function AppShell() {
  const [collapsed, setCollapsed] = useState(false);
  const location = useLocation();
  const navigate = useNavigate();
  const { setToken, clock, serviceStatus } = useLab();

  return (
    <div className="min-h-screen p-4 lg:p-6">
      <div className="mx-auto max-w-[1600px] grid grid-cols-1 lg:grid-cols-[auto_1fr] gap-4">
        <motion.aside animate={{ width: collapsed ? 88 : 248 }} className="panel h-fit lg:sticky lg:top-4 overflow-hidden">
          <div className="flex items-center justify-between mb-4">
            {!collapsed && <p className="text-sm font-semibold text-slate-200">CarConnect OS</p>}
            <button className="btn" onClick={() => setCollapsed((v) => !v)}>≡</button>
          </div>
          <nav className="space-y-2">
            {links.map((item) => (
              <Link
                key={item.to}
                to={item.to}
                className={`side-link ${location.pathname === item.to ? "side-link-active" : ""}`}
              >
                <span>{item.icon}</span>
                {!collapsed && <span>{item.label}</span>}
              </Link>
            ))}
          </nav>
          <button
            className="btn w-full mt-4"
            onClick={() => {
              localStorage.removeItem("carconnect_token");
              setToken("");
              navigate("/");
            }}
          >
            {!collapsed ? "Sign Out" : "⎋"}
          </button>
        </motion.aside>

        <section className="space-y-4">
          <header className="panel flex flex-wrap items-center justify-between gap-3">
            <div>
              <h1 className="text-xl lg:text-2xl font-semibold text-slate-100">Connected Vehicle Operating Surface</h1>
              <p className="text-sm text-slate-400">Driver: alex.driver · Vehicle: VH-0420 · OTA sync online</p>
            </div>
            <div className="flex gap-2 text-xs">
              <span className="status-pill">V2X {serviceStatus["v2x-service"]?.status || "checking"}</span>
              <span className="status-pill">{clock.toLocaleTimeString()}</span>
            </div>
          </header>
          <Outlet />
        </section>
      </div>
    </div>
  );
}
