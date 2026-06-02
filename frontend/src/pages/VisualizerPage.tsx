import { useEffect, useMemo, useState } from "react";
import { generateGraph, runAlgorithm } from "../api/client";
import { AlgorithmControls } from "../components/AlgorithmControls";
import { GraphCanvas } from "../components/GraphCanvas";
import { MetricsPanel } from "../components/MetricsPanel";
import { StepExplanation } from "../components/StepExplanation";
import { usePlayback } from "../hooks/usePlayback";
import type { AlgorithmName, AlgorithmRun, Graph, GraphGenerationConfig } from "../types";

const defaultConfig: GraphGenerationConfig = {
  graph_type: "random",
  node_count: 18,
  edge_density: 0.16,
  directed: false,
  weighted: true,
  min_weight: 1,
  max_weight: 9,
  seed: 42,
  grid_rows: 6,
  grid_cols: 7,
  wall_density: 0.1,
};

interface Props {
  onContextChange?: (context: { graph: Graph | null; startNode: string; goalNode: string; config: GraphGenerationConfig }) => void;
}

export function VisualizerPage({ onContextChange }: Props) {
  const [config, setConfig] = useState(defaultConfig);
  const [graph, setGraph] = useState<Graph | null>(null);
  const [run, setRun] = useState<AlgorithmRun | null>(null);
  const [algorithm, setAlgorithm] = useState<AlgorithmName>("astar");
  const [startNode, setStartNode] = useState("");
  const [goalNode, setGoalNode] = useState("");
  const [loading, setLoading] = useState(false);
  const playback = usePlayback(run?.steps.length ?? 0);
  const step = run?.steps[playback.index];

  async function handleGenerate(nextConfig = config) {
    setLoading(true);
    try {
      const generated = await generateGraph(nextConfig);
      setGraph(generated);
      setRun(null);
      setStartNode(generated.nodes[0]?.id ?? "");
      setGoalNode(generated.nodes[generated.nodes.length - 1]?.id ?? "");
    } finally {
      setLoading(false);
    }
  }

  async function handleRun() {
    if (!graph || !startNode || !goalNode) return;
    setLoading(true);
    try {
      const result = await runAlgorithm({ algorithm, graph, start_node: startNode, goal_node: goalNode, graph_config: config, save: true });
      setRun(result);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    handleGenerate(defaultConfig).catch(console.error);
  }, []);

  useEffect(() => {
    onContextChange?.({ graph, startNode, goalNode, config });
  }, [config, goalNode, graph, onContextChange, startNode]);

  const configSummary = useMemo(() => `${config.graph_type}, ${graph?.nodes.length ?? 0} nodes, ${graph?.edges.length ?? 0} edges`, [config.graph_type, graph]);

  return (
    <div className="grid gap-5 xl:grid-cols-[320px_minmax(0,1fr)_320px]">
      <aside className="space-y-4">
        <section className="panel">
          <h2>Graph Settings</h2>
          <div className="space-y-3">
            <label className="field">
              <span>Type</span>
              <select value={config.graph_type} onChange={(event) => setConfig({ ...config, graph_type: event.target.value as "random" | "grid" })}>
                <option value="random">Random graph</option>
                <option value="grid">Grid / maze</option>
              </select>
            </label>
            {config.graph_type === "random" ? (
              <>
                <NumberField label="Nodes" value={config.node_count} min={2} max={80} onChange={(node_count) => setConfig({ ...config, node_count })} />
                <RangeField label="Density" value={config.edge_density} min={0} max={1} step={0.01} onChange={(edge_density) => setConfig({ ...config, edge_density })} />
              </>
            ) : (
              <>
                <NumberField label="Rows" value={config.grid_rows} min={2} max={20} onChange={(grid_rows) => setConfig({ ...config, grid_rows })} />
                <NumberField label="Cols" value={config.grid_cols} min={2} max={20} onChange={(grid_cols) => setConfig({ ...config, grid_cols })} />
                <RangeField label="Walls" value={config.wall_density} min={0} max={0.4} step={0.01} onChange={(wall_density) => setConfig({ ...config, wall_density })} />
              </>
            )}
            <div className="grid grid-cols-2 gap-2">
              <label className="check"><input type="checkbox" checked={config.directed} disabled={config.graph_type === "grid"} onChange={(event) => setConfig({ ...config, directed: event.target.checked })} /> Directed</label>
              <label className="check"><input type="checkbox" checked={config.weighted} onChange={(event) => setConfig({ ...config, weighted: event.target.checked })} /> Weighted</label>
            </div>
            <NumberField label="Seed" value={config.seed ?? 0} min={0} max={999999} onChange={(seed) => setConfig({ ...config, seed })} />
            <button className="primary-button w-full" onClick={() => handleGenerate()} disabled={loading}>Generate Graph</button>
            <p className="text-xs text-slate-500">{configSummary}</p>
          </div>
        </section>
        <MetricsPanel metrics={run?.metrics} />
      </aside>

      <main className="surface overflow-hidden p-0">
        <div className="border-b border-line p-4">
          <AlgorithmControls graph={graph} algorithm={algorithm} setAlgorithm={setAlgorithm} startNode={startNode} setStartNode={setStartNode} goalNode={goalNode} setGoalNode={setGoalNode} onRun={handleRun} isLoading={loading} playback={playback} stepCount={run?.steps.length ?? 0} />
        </div>
        <GraphCanvas graph={graph} step={step} startNode={startNode} goalNode={goalNode} />
      </main>

      <aside className="space-y-4">
        <StepExplanation step={step} />
        <section className="panel">
          <h2>Legend</h2>
          <div className="grid grid-cols-2 gap-2 text-sm">
            {["Start", "Goal", "Current", "Frontier", "Explored", "Path"].map((label) => <span key={label} className={`legend ${label.toLowerCase()}`}>{label}</span>)}
          </div>
        </section>
      </aside>
    </div>
  );
}

function NumberField({ label, value, min, max, onChange }: { label: string; value: number; min: number; max: number; onChange: (value: number) => void }) {
  return <label className="field"><span>{label}</span><input type="number" min={min} max={max} value={value} onChange={(event) => onChange(Number(event.target.value))} /></label>;
}

function RangeField({ label, value, min, max, step, onChange }: { label: string; value: number; min: number; max: number; step: number; onChange: (value: number) => void }) {
  return <label className="field"><span>{label}: {value.toFixed(2)}</span><input type="range" min={min} max={max} step={step} value={value} onChange={(event) => onChange(Number(event.target.value))} /></label>;
}
