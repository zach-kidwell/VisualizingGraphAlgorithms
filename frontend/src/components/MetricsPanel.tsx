import type { AlgorithmMetrics } from "../types";

interface Props {
  metrics?: AlgorithmMetrics;
}

export function MetricsPanel({ metrics }: Props) {
  const rows = [
    ["Found", metrics?.found ? "Yes" : "No"],
    ["Nodes expanded", metrics?.nodes_expanded ?? "-"],
    ["Edges checked", metrics?.edges_checked ?? "-"],
    ["Path length", metrics?.path_length ?? "-"],
    ["Path cost", metrics?.path_cost ?? "-"],
    ["Steps", metrics?.steps ?? "-"],
    ["Runtime", metrics ? `${metrics.runtime_ms} ms` : "-"],
    ["Max frontier", metrics?.max_frontier_size ?? "-"],
  ];

  return (
    <section className="panel">
      <h2>Metrics</h2>
      <div className="grid grid-cols-2 gap-2">
        {rows.map(([label, value]) => (
          <div key={label} className="metric">
            <span>{label}</span>
            <strong>{value}</strong>
          </div>
        ))}
      </div>
    </section>
  );
}
