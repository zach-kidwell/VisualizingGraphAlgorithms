import { useEffect, useState } from "react";
import { getComplexities } from "../api/client";
import type { ComplexityInfo } from "../types";

export function ComplexityTable() {
  const [items, setItems] = useState<ComplexityInfo[]>([]);

  useEffect(() => {
    getComplexities().then(setItems).catch(console.error);
  }, []);

  return (
    <section className="surface">
      <div className="section-heading">
        <div>
          <p>Reference</p>
          <h1>Complexity Comparison</h1>
        </div>
      </div>
      <div className="overflow-x-auto">
        <table className="data-table">
          <thead>
            <tr>
              <th>Algorithm</th>
              <th>Complete</th>
              <th>Optimal</th>
              <th>Time</th>
              <th>Space</th>
              <th>Weighted</th>
              <th>Heuristic</th>
              <th>Best use case</th>
            </tr>
          </thead>
          <tbody>
            {items.map((item) => (
              <tr key={item.algorithm}>
                <td>{item.algorithm}</td>
                <td>{item.complete}</td>
                <td>{item.optimal}</td>
                <td>{item.time_complexity}</td>
                <td>{item.space_complexity}</td>
                <td>{item.weighted_edges}</td>
                <td>{item.uses_heuristic}</td>
                <td>{item.best_use_case}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
