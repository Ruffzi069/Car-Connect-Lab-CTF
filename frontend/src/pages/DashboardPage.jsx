import { Area, AreaChart, Line, LineChart, ResponsiveContainer, XAxis, YAxis } from "recharts";

import { Card } from "../components/AppShell";
import { useLab } from "../labContext";

export function DashboardPage() {
  const { speed, setSpeed, climate, setClimate, serviceStatus } = useLab();
  const speedSeries = [{ t: "08:00", v: 32 }, { t: "08:10", v: 56 }, { t: "08:20", v: speed }];
  const routeSeries = [{ p: 11 }, { p: 18 }, { p: 16 }, { p: 23 }];

  return (
    <div className="grid xl:grid-cols-[1.2fr_1.6fr_1fr] gap-4">
      <div className="space-y-4">
        <Card title="Vehicle Frame" subtitle="Wheel, ECU, battery status">
          <div className="metric"><span>Front Left Tire</span><strong>34 PSI</strong></div>
          <div className="metric"><span>ECU Health</span><strong>Stable</strong></div>
          <div className="metric"><span>Battery</span><strong>82%</strong></div>
        </Card>
        <Card title="Climate">
          <p className="text-sm text-slate-300 mb-2">Cabin: {climate} C</p>
          <input type="range" min="16" max="30" value={climate} onChange={(e) => setClimate(Number(e.target.value))} className="w-full" />
        </Card>
      </div>
      <div className="space-y-4">
        <Card title="Navigation + Analytics">
          <div className="h-40">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={routeSeries}><XAxis hide /><YAxis hide /><Line dataKey="p" stroke="#38bdf8" strokeWidth={2} /></LineChart>
            </ResponsiveContainer>
          </div>
          <p className="text-xs text-slate-400 mt-2">NeoCity Sector 7 -&gt; ArcLine Highway</p>
        </Card>
        <Card title="Speedometer">
          <p className="text-4xl text-slate-100 font-semibold">{speed} km/h</p>
          <input type="range" min="0" max="180" value={speed} onChange={(e) => setSpeed(Number(e.target.value))} className="w-full mt-3" />
          <div className="h-24 mt-2">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={speedSeries}><XAxis hide /><YAxis hide /><Area dataKey="v" stroke="#0ea5e9" fill="#0ea5e933" /></AreaChart>
            </ResponsiveContainer>
          </div>
        </Card>
      </div>
      <div className="space-y-4">
        <Card title="Live Alerts" subtitle="OTA + V2X + engineering notes">
          <p className="text-sm text-amber-300">Auth mode fallback: HS256</p>
          <p className="text-sm text-slate-300 mt-2">OTA validator in engineering mode</p>
          <p className="text-sm text-slate-300 mt-2">V2X compatibility verifier active</p>
        </Card>
        <Card title="Control Plane">
          <pre className="text-xs text-slate-300 whitespace-pre-wrap">{JSON.stringify(serviceStatus, null, 2)}</pre>
        </Card>
      </div>
    </div>
  );
}
