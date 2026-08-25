import { Card } from "../components/AppShell";
import { useLab } from "../labContext";

export function DriverProfilePage() {
  const { API, authHeaders, output, setOutput } = useLab();

  return (
    <div className="grid lg:grid-cols-2 gap-4">
      <Card title="Driver Profile System" subtitle="Identity, permissions, connected devices">
        <button className="btn-primary" onClick={async () => {
          const data = await (await fetch(`${API}/api/admin/profile`, { headers: authHeaders })).json();
          setOutput(JSON.stringify(data, null, 2));
        }}>
          Load Profile
        </button>
      </Card>
      <Card title="Profile Data">
        <pre className="text-xs whitespace-pre-wrap text-slate-300">{output}</pre>
      </Card>
    </div>
  );
}
