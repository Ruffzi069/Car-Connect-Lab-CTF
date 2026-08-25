import { Card } from "../components/AppShell";
import { useLab } from "../labContext";

export function TelemetryPage() {
  const { API, authHeaders, telemetryId, setTelemetryId, output, setOutput } = useLab();
  const isVip = telemetryId === "VH-0001";

  return (
    <div className="grid lg:grid-cols-2 gap-4">
      <Card title="Vehicle Telemetry View" subtitle="Trip replay, sensor feed, infrastructure comms">
        <input className="field" value={telemetryId} onChange={(e) => setTelemetryId(e.target.value)} />
        <button className="btn-primary mt-3" onClick={async () => {
          const data = await (await fetch(`${API}/api/telemetry/${telemetryId}`, { headers: authHeaders })).json();
          setOutput(JSON.stringify(data, null, 2));
        }}>
          Load Telemetry
        </button>
        {isVip && <p className="text-sm text-amber-300 mt-3">VIP telemetry profile detected: executive channel.</p>}
      </Card>
      <Card title="Telemetry Output">
        <pre className="text-xs whitespace-pre-wrap text-slate-300">{output}</pre>
      </Card>
    </div>
  );
}
