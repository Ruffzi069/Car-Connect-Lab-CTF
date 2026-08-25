import { Card } from "../components/AppShell";
import { useLab } from "../labContext";

export function GraphqlPage() {
  const { API, output, setOutput } = useLab();

  return (
    <div className="grid lg:grid-cols-2 gap-4">
      <Card title="GraphQL Engineering Explorer" subtitle="Schema relations and experimental mutations">
        <div className="space-x-2">
          <button className="btn-primary" onClick={async () => {
            const q = { query: "{ __schema { mutationType { name } } }" };
            const data = await (await fetch(`${API}/graphql`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(q) })).json();
            setOutput(JSON.stringify(data, null, 2));
          }}>
            Introspection Probe
          </button>
          <button className="btn-primary" onClick={async () => {
            const q = { query: "mutation { generateAdminSession(username:\"ceo.driver\") }" };
            const data = await (await fetch(`${API}/graphql`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(q) })).json();
            setOutput(JSON.stringify(data, null, 2));
          }}>
            Generate Admin Session
          </button>
        </div>
      </Card>
      <Card title="Explorer Output">
        <pre className="text-xs whitespace-pre-wrap text-slate-300">{output}</pre>
      </Card>
    </div>
  );
}
