import { useState } from "react";

import { Card } from "../components/AppShell";
import { useLab } from "../labContext";

export function OtaPage() {
  const { API, output, setOutput } = useLab();
  const [url, setUrl] = useState("http://example.com/manifest.json");
  const [logs, setLogs] = useState("");

  return (
    <div className="grid lg:grid-cols-2 gap-4">
      <Card title="OTA Engineering Center" subtitle="Manifest validation, ECU targeting, rollback">
        <input className="field" value={url} onChange={(e) => setUrl(e.target.value)} />
        <button className="btn-primary mt-3" onClick={async () => {
          setLogs("[INFO] Fetching firmware manifest...\n[DEBUG] Internal validation enabled");
          const data = await (await fetch(`${API}/api/ota/fetch-manifest`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ firmware_url: url, debug: true })
          })).json();
          setOutput(JSON.stringify(data, null, 2));
          setLogs((prev) => `${prev}\n[ERROR] Manifest parsing failed\n[TRACE] Response body returned from admin-service`);
        }}>
          Validate Firmware URL
        </button>
        <pre className="text-xs mt-3 text-slate-300 whitespace-pre-wrap">{logs}</pre>
      </Card>
      <Card title="Manifest Output">
        <pre className="text-xs whitespace-pre-wrap text-slate-300">{output}</pre>
      </Card>
    </div>
  );
}
