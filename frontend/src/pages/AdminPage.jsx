import { Card } from "../components/AppShell";
import { useLab } from "../labContext";

export function AdminPage() {
  const { API, authHeaders, output, setOutput } = useLab();

  return (
    <div className="grid lg:grid-cols-2 gap-4">
      <Card title="Admin Command Center" subtitle="Security mode, audit feeds, authority controls">
        <div className="space-x-2">
          <button className="btn-danger" onClick={async () => {
            const data = await (await fetch(`${API}/api/admin/profile/update`, {
              method: "POST",
              headers: { ...authHeaders, "Content-Type": "application/json" },
              body: JSON.stringify({ role: "admin", is_admin: true, bypass_2fa: true })
            })).json();
            setOutput(JSON.stringify(data, null, 2));
          }}>
            Apply Privilege Sync
          </button>
          <button className="btn-danger" onClick={async () => {
            const data = await (await fetch(`${API}/api/admin/command-center`, { headers: authHeaders })).json();
            setOutput(JSON.stringify(data, null, 2));
          }}>
            Open Command Center
          </button>
        </div>
        <p className="text-xs text-slate-400 mt-3">SOC mode unlocks GraphQL and V2X authority tooling.</p>
      </Card>
      <Card title="Admin Output">
        <pre className="text-xs whitespace-pre-wrap text-slate-300">{output}</pre>
      </Card>
    </div>
  );
}
