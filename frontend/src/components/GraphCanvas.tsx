import cytoscape, { Core } from "cytoscape";
import { useEffect, useRef } from "react";
import type { AlgorithmStep, Graph } from "../types";

interface Props {
  graph: Graph | null;
  step?: AlgorithmStep;
  startNode?: string;
  goalNode?: string;
}

export function GraphCanvas({ graph, step, startNode, goalNode }: Props) {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const cyRef = useRef<Core | null>(null);

  useEffect(() => {
    if (!containerRef.current || !graph) return;
    cyRef.current?.destroy();
    const elements = [
      ...graph.nodes.map((node) => ({
        data: { id: node.id, label: node.label ?? node.id },
        position: { x: node.x, y: node.y },
      })),
      ...graph.edges.map((edge) => ({
        data: {
          id: edge.id,
          source: edge.source,
          target: edge.target,
          label: graph.weighted ? String(edge.weight) : "",
        },
      })),
    ];
    cyRef.current = cytoscape({
      container: containerRef.current,
      elements,
      layout: { name: "preset", fit: true, padding: 42 },
      wheelSensitivity: 0.2,
      style: [
        {
          selector: "node",
          style: {
            "background-color": "#e6efed",
            "border-color": "#7a8b88",
            "border-width": 1,
            color: "#172026",
            label: "data(label)",
            "font-size": 12,
            "font-weight": 700,
            "text-valign": "center",
            "text-halign": "center",
            width: 36,
            height: 36,
          },
        },
        {
          selector: "edge",
          style: {
            width: 2,
            "line-color": "#9aa8a5",
            "target-arrow-color": "#9aa8a5",
            "target-arrow-shape": graph.directed ? "triangle" : "none",
            "curve-style": "bezier",
            label: "data(label)",
            "font-size": 10,
            "text-background-color": "#ffffff",
            "text-background-opacity": 0.9,
            "text-background-padding": "2px",
          },
        },
        { selector: ".start", style: { "background-color": "#0f766e", color: "#ffffff", "border-color": "#0f766e" } },
        { selector: ".goal", style: { "background-color": "#be123c", color: "#ffffff", "border-color": "#be123c" } },
        { selector: ".frontier", style: { "background-color": "#f59e0b", "border-color": "#b45309" } },
        { selector: ".explored", style: { "background-color": "#cbd5d1", "border-color": "#70807d" } },
        { selector: ".current", style: { "background-color": "#2563eb", color: "#ffffff", "border-width": 3, "border-color": "#1d4ed8" } },
        { selector: ".path", style: { "background-color": "#16a34a", color: "#ffffff", "border-color": "#15803d" } },
        { selector: ".considered", style: { "line-color": "#f97316", "target-arrow-color": "#f97316", width: 4 } },
        { selector: ".pathEdge", style: { "line-color": "#16a34a", "target-arrow-color": "#16a34a", width: 5 } },
      ],
    });
    return () => {
      cyRef.current?.destroy();
      cyRef.current = null;
    };
  }, [graph]);

  useEffect(() => {
    const cy = cyRef.current;
    if (!cy || !graph) return;
    cy.elements().removeClass("start goal frontier explored current path considered pathEdge");
    if (startNode) cy.getElementById(startNode).addClass("start");
    if (goalNode) cy.getElementById(goalNode).addClass("goal");
    step?.explored.forEach((id) => cy.getElementById(id).addClass("explored"));
    step?.frontier.forEach((id) => cy.getElementById(id).addClass("frontier"));
    step?.considered_edges.forEach((id) => cy.getElementById(id).addClass("considered"));
    step?.current_path.forEach((id) => cy.getElementById(id).addClass("path"));
    step?.final_path.forEach((id) => cy.getElementById(id).addClass("path"));
    if (step?.current_node) cy.getElementById(step.current_node).addClass("current");
    const activePath = step?.final_path.length ? step.final_path : step?.current_path ?? [];
    for (let i = 0; i < activePath.length - 1; i += 1) {
      const source = activePath[i];
      const target = activePath[i + 1];
      const edge = graph.edges.find(
        (item) => (item.source === source && item.target === target) || (!graph.directed && item.source === target && item.target === source)
      );
      if (edge) cy.getElementById(edge.id).addClass("pathEdge");
    }
  }, [graph, goalNode, startNode, step]);

  if (!graph) {
    return <div className="flex h-full min-h-[520px] items-center justify-center text-sm text-slate-500">Generate a graph to begin.</div>;
  }

  return <div ref={containerRef} className="h-full min-h-[520px] w-full" aria-label="Graph visualization" />;
}
