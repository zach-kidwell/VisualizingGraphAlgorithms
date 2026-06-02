import { Trash2 } from "lucide-react";
import { useEffect, useState } from "react";
import { deleteRun, getRuns } from "../api/client";
import type { SavedRunSummary } from "../types";
import { algorithmLabels } from "../utils/labels";

export function SavedRunsPage() {
  const [runs, setRuns] = useState<SavedRunSummary[]>([]);

  async function refresh() {
    setRuns(await getRuns());
  }

  async function remove(id: number) {
    await deleteRun(id);
    await refresh();
  }

  useEffect(() => {
    refresh().catch(console.error);
  }, []);

  return (
    <section className="surface">
      <div className="section-heading"><div><p>Persistence</p><h1>Saved Runs</h1></div></div>
      <div className="overflow-x-auto">
        <table className="data-table">
          <thead><tr><th>Algorithm</th><th>Route</th><th>Found</th><th>Cost</th><th>Expanded</th><th>Runtime</th><th>Created</th><th></th></tr></thead>
          <tbody>
            {runs.map((run) => (
              <tr key={run.id}>
                <td>{algorithmLabels[run.algorithm]}</td>
                <td>{run.start_node} {"->"} {run.goal_node}</td>
                <td>{run.metrics.found ? "Yes" : "No"}</td>
                <td>{run.metrics.path_cost}</td>
                <td>{run.metrics.nodes_expanded}</td>
                <td>{run.metrics.runtime_ms} ms</td>
                <td>{new Date(run.created_at).toLocaleString()}</td>
                <td><button className="icon-button" title="Delete run" onClick={() => remove(run.id)}><Trash2 size={16} /></button></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
