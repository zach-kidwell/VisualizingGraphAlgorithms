import { useState } from "react";
import { compareAlgorithms } from "../api/client";
import { ComparisonPanel } from "../components/ComparisonPanel";
import { GraphCanvas } from "../components/GraphCanvas";
import type { CompareResult, Graph, GraphGenerationConfig } from "../types";
import { algorithms } from "../utils/labels";

interface Props {
  graph: Graph | null;
  startNode: string;
  goalNode: string;
  config?: GraphGenerationConfig;
}

export function ComparePage({ graph, startNode, goalNode, config }: Props) {
  const [results, setResults] = useState<CompareResult[]>([]);
  const [selected, setSelected] = useState<CompareResult | null>(null);
  const [loading, setLoading] = useState(false);
  const selectedFinalStep = selected?.steps[selected.steps.length - 1];

  async function runCompare() {
    if (!graph || !startNode || !goalNode) return;
    setLoading(true);
    try {
      const payload = await compareAlgorithms({ algorithms, graph, start_node: startNode, goal_node: goalNode, graph_config: config, save: false });
      setResults(payload);
      setSelected(payload[0] ?? null);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="space-y-5">
      <div className="surface">
        <div className="section-heading">
          <div><p>Same graph, different strategies</p><h1>Algorithm Comparison</h1></div>
          <button className="primary-button" onClick={runCompare} disabled={!graph || loading}>{loading ? "Comparing" : "Run All"}</button>
        </div>
        <ComparisonPanel results={results} />
      </div>
      <div className="grid gap-5 lg:grid-cols-[1fr_280px]">
        <div className="surface p-0"><GraphCanvas graph={graph} step={selectedFinalStep} startNode={startNode} goalNode={goalNode} /></div>
        <aside className="panel">
          <h2>Result View</h2>
          <div className="space-y-2">
            {results.map((item) => (
              <button key={item.algorithm} className="secondary-button w-full" onClick={() => setSelected(item)}>{item.algorithm.toUpperCase()}</button>
            ))}
          </div>
        </aside>
      </div>
    </section>
  );
}
