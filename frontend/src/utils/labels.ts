import type { AlgorithmName } from "../types";

export const algorithmLabels: Record<AlgorithmName, string> = {
  bfs: "BFS",
  dfs: "DFS",
  ucs: "UCS / Dijkstra",
  greedy: "Greedy Best-First",
  astar: "A*",
  grover: "Grover",
};

export const algorithms: AlgorithmName[] = ["bfs", "dfs", "ucs", "greedy", "astar", "grover"];
