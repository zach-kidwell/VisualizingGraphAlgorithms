import { Atom, Calculator } from "lucide-react";
import { useState } from "react";
import { runShor } from "../api/client";
import type { ShorRun } from "../types";

export function ShorPage() {
  const [n, setN] = useState(15);
  const [base, setBase] = useState("");
  const [seed, setSeed] = useState(7);
  const [run, setRun] = useState<ShorRun | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function simulate() {
    setLoading(true);
    setError("");
    try {
      const payload = await runShor({
        n,
        base: base.trim() ? Number(base) : null,
        seed,
      });
      setRun(payload);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unable to run Shor simulation.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="grid gap-5 lg:grid-cols-[340px_minmax(0,1fr)]">
      <aside className="space-y-4">
        <section className="panel">
          <h2>Shor Simulator</h2>
          <div className="space-y-3">
            <label className="field">
              <span>Integer to factor</span>
              <input type="number" min={3} max={99991} value={n} onChange={(event) => setN(Number(event.target.value))} />
            </label>
            <label className="field">
              <span>Base a</span>
              <input placeholder="Auto select" value={base} onChange={(event) => setBase(event.target.value)} />
            </label>
            <label className="field">
              <span>Seed</span>
              <input type="number" value={seed} onChange={(event) => setSeed(Number(event.target.value))} />
            </label>
            <button className="primary-button w-full" onClick={simulate} disabled={loading}>
              <Calculator size={16} className="mr-2" />
              {loading ? "Simulating" : "Simulate"}
            </button>
            {error && <p className="rounded-md border border-rose bg-rose/10 p-3 text-sm font-semibold text-rose">{error}</p>}
          </div>
        </section>

        <section className="panel">
          <h2>Metrics</h2>
          <div className="grid grid-cols-2 gap-2">
            <Metric label="Success" value={run?.metrics.success ? "Yes" : "No"} />
            <Metric label="Factors" value={run?.metrics.factors.length ? run.metrics.factors.join(" x ") : "-"} />
            <Metric label="Base" value={run?.metrics.base ?? "-"} />
            <Metric label="Period" value={run?.metrics.period ?? "-"} />
            <Metric label="Attempts" value={run?.metrics.attempts ?? "-"} />
            <Metric label="Runtime" value={run ? `${run.metrics.runtime_ms} ms` : "-"} />
          </div>
        </section>
      </aside>

      <main className="surface">
        <div className="section-heading">
          <div>
            <p>Quantum algorithm simulation</p>
            <h1>Shor's Algorithm</h1>
          </div>
          <Atom className="text-teal" size={34} />
        </div>
        <p className="mb-5 max-w-4xl text-sm leading-6 text-slate-600">
          This page simulates the classical control flow around Shor's algorithm for small integers. The period-finding step is calculated classically here so the app can show each decision deterministically.
        </p>

        {run ? (
          <div className="space-y-3">
            {run.steps.map((step) => (
              <article key={step.step} className="shor-step">
                <span>{step.step + 1}</span>
                <div>
                  <h3>{step.title}</h3>
                  <strong>{step.value}</strong>
                  <p>{step.notes}</p>
                </div>
              </article>
            ))}
          </div>
        ) : (
          <div className="flex min-h-[360px] items-center justify-center rounded-lg border border-dashed border-line bg-panel text-sm font-semibold text-slate-500">
            Simulate an input such as 15, 21, 33, or 35.
          </div>
        )}
      </main>
    </div>
  );
}

function Metric({ label, value }: { label: string; value: string | number }) {
  return (
    <div className="metric">
      <span>{label}</span>
      <strong>{value}</strong>
    </div>
  );
}
