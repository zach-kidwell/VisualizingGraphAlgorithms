import { Atom, BarChart3, Database, GitCompare, Network } from "lucide-react";
import type { ReactNode } from "react";
import { useCallback, useState } from "react";
import { ComplexityTable } from "./components/ComplexityTable";
import { ComparePage } from "./pages/ComparePage";
import { SavedRunsPage } from "./pages/SavedRunsPage";
import { ShorPage } from "./pages/ShorPage";
import { VisualizerPage } from "./pages/VisualizerPage";
import type { Graph, GraphGenerationConfig } from "./types";

type Tab = "visualizer" | "compare" | "shor" | "complexity" | "saved";

export default function App() {
  const [tab, setTab] = useState<Tab>("visualizer");
  const [shared, setShared] = useState<{
    graph: Graph | null;
    startNode: string;
    goalNode: string;
    config?: GraphGenerationConfig;
  }>({ graph: null, startNode: "", goalNode: "" });
  const updateShared = useCallback((context: { graph: Graph | null; startNode: string; goalNode: string; config: GraphGenerationConfig }) => {
    setShared(context);
  }, []);

  return (
    <div className="min-h-screen bg-[#edf2f1] text-ink">
      <header className="border-b border-line bg-white/85 backdrop-blur">
        <div className="mx-auto flex max-w-[1600px] flex-wrap items-center justify-between gap-4 px-5 py-4">
          <div>
            <p className="text-xs font-bold uppercase tracking-[0.18em] text-teal">Full-stack algorithm lab</p>
            <h1 className="text-2xl font-black">Visualizing Graph Algorithms</h1>
          </div>
          <nav className="flex flex-wrap gap-2">
            <NavButton active={tab === "visualizer"} onClick={() => setTab("visualizer")} icon={<Network size={16} />} label="Visualizer" />
            <NavButton active={tab === "compare"} onClick={() => setTab("compare")} icon={<GitCompare size={16} />} label="Compare" />
            <NavButton active={tab === "shor"} onClick={() => setTab("shor")} icon={<Atom size={16} />} label="Shor" />
            <NavButton active={tab === "complexity"} onClick={() => setTab("complexity")} icon={<BarChart3 size={16} />} label="Complexity" />
            <NavButton active={tab === "saved"} onClick={() => setTab("saved")} icon={<Database size={16} />} label="Saved Runs" />
          </nav>
        </div>
      </header>
      <div className="mx-auto max-w-[1600px] px-5 py-5">
        {tab === "visualizer" && <VisualizerPage onContextChange={updateShared} />}
        {tab === "compare" && <ComparePage graph={shared.graph} startNode={shared.startNode} goalNode={shared.goalNode} config={shared.config} />}
        {tab === "shor" && <ShorPage />}
        {tab === "complexity" && <ComplexityTable />}
        {tab === "saved" && <SavedRunsPage />}
      </div>
    </div>
  );
}

function NavButton({ active, onClick, icon, label }: { active: boolean; onClick: () => void; icon: ReactNode; label: string }) {
  return (
    <button className={active ? "nav-button nav-button-active" : "nav-button"} onClick={onClick}>
      {icon}
      {label}
    </button>
  );
}
