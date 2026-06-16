import type { AlgorithmStep } from "../types";

export function StepExplanation({ step }: { step?: AlgorithmStep }) {
  return (
    <section className="panel">
      <h2>Step Explanation</h2>
      {step ? (
        <div className="space-y-3 text-sm text-slate-700">
          <p className="leading-6">{step.notes}</p>
          <div className="grid grid-cols-2 gap-2">
            <div className="metric"><span>Current</span><strong>{step.current_node ?? "-"}</strong></div>
            <div className="metric"><span>Cost</span><strong>{step.current_cost}</strong></div>
            <div className="metric"><span>Frontier</span><strong>{step.frontier.length}</strong></div>
            <div className="metric"><span>Explored</span><strong>{step.explored.length}</strong></div>
          </div>
          <p className="break-words text-xs text-slate-500">Path / active states: {step.current_path.join(" -> ") || "-"}</p>
        </div>
      ) : (
        <p className="text-sm text-slate-500">Run an algorithm to see each decision the backend produced.</p>
      )}
    </section>
  );
}
