import { Card } from "../components/AppShell";
import { useLab } from "../labContext";

export function FleetPage() {
  const { API, authHeaders, output, setOutput } = useLab();

  return (
    <div className="grid lg:grid-cols-2 gap-4">
      <Card title="Fleet Management Console" subtitle="Unlocks with fleet_manager role">
        <button className="btn-primary" onClick={async () => {
          const data = await (await fetch(`${API}/api/fleet/vehicles`, { headers: authHeaders })).json();
          setOutput(JSON.stringify(data, null, 2));
        }}>
          Request Fleet Feed
        </button>
        <p className="text-xs text-slate-400 mt-3">Hint: migration to RS256 postponed.</p>
      </Card>
      <Card title="Fleet Output">
        <pre className="text-xs whitespace-pre-wrap text-slate-300">{output}</pre>
      </Card>
    </div>
  );
}
