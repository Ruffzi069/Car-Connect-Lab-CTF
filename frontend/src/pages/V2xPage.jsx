import { Card } from "../components/AppShell";
import { useLab } from "../labContext";

export function V2xPage() {
  const { API, authHeaders, output, setOutput, setBroadcastResult } = useLab();

  return (
    <div className="space-y-4">
      <div className="grid lg:grid-cols-3 gap-4">
        <Card title="Topology Map" subtitle="Smart city trust links">
          <p className="text-sm text-slate-300">VH-0420 -&gt; Signal-19</p>
          <p className="text-sm text-slate-300">VH-0001 -&gt; Signal-04</p>
          <p className="text-sm text-amber-300 mt-2">Legacy verifier active</p>
        </Card>
        <Card title="PQC Key Hierarchy" subtitle="Enumerate key ownership">
          <div className="space-y-2">
            <button className="btn-primary w-full" onClick={async () => {
              const data = await (await fetch(`${API}/api/v2x/keys/key-100`, { headers: authHeaders })).json();
              setOutput(JSON.stringify(data, null, 2));
            }}>Load key-100</button>
            <button className="btn-primary w-full" onClick={async () => {
              const data = await (await fetch(`${API}/api/v2x/keys/key-root-01`, { headers: authHeaders })).json();
              setOutput(JSON.stringify(data, null, 2));
            }}>Load key-root-01</button>
          </div>
        </Card>
        <Card title="Broadcast Authority" subtitle="Override packet injection">
          <button className="btn-danger w-full" onClick={async () => {
            const data = await (await fetch(`${API}/api/v2x/broadcast/verify`, { method: "POST", headers: authHeaders })).json();
            setBroadcastResult(JSON.stringify(data, null, 2));
            setOutput(JSON.stringify(data, null, 2));
          }}>
            Inject Broadcast
          </button>
        </Card>
      </div>
      <Card title="V2X Output">
        <pre className="text-xs whitespace-pre-wrap text-slate-300">{output}</pre>
      </Card>
    </div>
  );
}
