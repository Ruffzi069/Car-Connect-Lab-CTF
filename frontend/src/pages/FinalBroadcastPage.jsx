import { motion } from "framer-motion";

import { Card } from "../components/AppShell";
import { useLab } from "../labContext";

export function FinalBroadcastPage() {
  const { broadcastResult } = useLab();

  return (
    <div className="space-y-4">
      <Card title="Final Broadcast Override" subtitle="Emergency propagation monitor">
        <p className="text-sm text-slate-300">Run broadcast injection from V2X page, then review compromise state here.</p>
      </Card>
      <motion.section initial={{ opacity: 0.5 }} animate={{ opacity: 1 }} className="panel border-red-500/50">
        <h3 className="text-2xl font-semibold text-red-300">Network Compromise Visualization</h3>
        <div className="mt-4 h-28 rounded-xl bg-red-500/15 animate-pulse" />
        <pre className="mt-4 text-sm text-slate-200 whitespace-pre-wrap">{broadcastResult || "No override packet accepted yet."}</pre>
      </motion.section>
    </div>
  );
}
