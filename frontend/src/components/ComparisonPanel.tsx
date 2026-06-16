import type { CompareResult } from "../types";
import { algorithmLabels } from "../utils/labels";

export function ComparisonPanel({ results }: { results: CompareResult[] }) {
  if (!results.length) {
    return <p className="text-sm text-slate-500">Run comparison to evaluate all algorithms on the same graph.</p>;
  }
  const fastest = Math.min(...results.map((item) => item.metrics.runtime_ms));
  const pathResults = results.filter((item) => item.algorithm !== "grover" && item.metrics.found);
  const cheapest = pathResults.length ? Math.min(...pathResults.map((item) => item.metrics.path_cost)) : Number.NaN;
  const fewestExpanded = Math.min(...results.map((item) => item.metrics.nodes_expanded));

  return (
    <div className="grid gap-3 lg:grid-cols-5">
      {results.map((item) => (
        <article key={item.algorithm} className="result-card">
          <h3>{algorithmLabels[item.algorithm]}</h3>
          <p>{item.metrics.found ? item.final_path.join(" -> ") : "No path found"}</p>
          <div className="space-y-2 text-sm">
            <Badge active={item.metrics.runtime_ms === fastest} label={`${item.metrics.runtime_ms} ms`} />
            <Badge active={item.algorithm !== "grover" && item.metrics.path_cost === cheapest} label={item.algorithm === "grover" ? "node search" : `cost ${item.metrics.path_cost}`} />
            <Badge active={item.metrics.nodes_expanded === fewestExpanded} label={`${item.metrics.nodes_expanded} expanded`} />
            <Badge active={Boolean(item.optimal)} label={item.optimal === null || item.optimal === undefined ? "not pathfinding" : item.optimal ? "optimal" : "not optimal"} />
          </div>
        </article>
      ))}
    </div>
  );
}

function Badge({ active, label }: { active: boolean; label: string }) {
  return <span className={active ? "badge badge-active" : "badge"}>{label}</span>;
}
