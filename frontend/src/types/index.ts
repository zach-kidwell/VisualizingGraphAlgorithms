export type AlgorithmName = "bfs" | "dfs" | "ucs" | "greedy" | "astar" | "grover";

export interface GraphNode {
  id: string;
  label?: string;
  x: number;
  y: number;
}

export interface GraphEdge {
  id: string;
  source: string;
  target: string;
  weight: number;
  directed: boolean;
}

export interface Graph {
  nodes: GraphNode[];
  edges: GraphEdge[];
  directed: boolean;
  weighted: boolean;
  graph_type: "random" | "grid";
}

export interface GraphGenerationConfig {
  graph_type: "random" | "grid";
  node_count: number;
  edge_density: number;
  directed: boolean;
  weighted: boolean;
  min_weight: number;
  max_weight: number;
  seed?: number;
  grid_rows: number;
  grid_cols: number;
  wall_density: number;
}

export interface AlgorithmStep {
  step: number;
  current_node?: string | null;
  frontier: string[];
  explored: string[];
  considered_edges: string[];
  current_path: string[];
  final_path: string[];
  current_cost: number;
  notes: string;
}

export interface AlgorithmMetrics {
  nodes_expanded: number;
  edges_checked: number;
  path_length: number;
  path_cost: number;
  steps: number;
  runtime_ms: number;
  max_frontier_size: number;
  found: boolean;
}

export interface AlgorithmRun {
  id?: number;
  algorithm: AlgorithmName;
  graph: Graph;
  graph_config?: GraphGenerationConfig;
  start_node: string;
  goal_node: string;
  steps: AlgorithmStep[];
  metrics: AlgorithmMetrics;
  created_at?: string;
}

export interface CompareResult {
  algorithm: AlgorithmName;
  final_path: string[];
  metrics: AlgorithmMetrics;
  steps: AlgorithmStep[];
  optimal?: boolean | null;
}

export interface ComplexityInfo {
  algorithm: string;
  complete: string;
  optimal: string;
  time_complexity: string;
  space_complexity: string;
  weighted_edges: string;
  uses_heuristic: string;
  best_use_case: string;
}

export interface SavedRunSummary {
  id: number;
  algorithm: AlgorithmName;
  start_node: string;
  goal_node: string;
  metrics: AlgorithmMetrics;
  created_at: string;
}

export interface ShorStep {
  step: number;
  title: string;
  value: string;
  notes: string;
}

export interface ShorMetrics {
  input_number: number;
  base?: number | null;
  period?: number | null;
  factors: number[];
  attempts: number;
  runtime_ms: number;
  simulated: boolean;
  success: boolean;
}

export interface ShorRun {
  n: number;
  steps: ShorStep[];
  metrics: ShorMetrics;
}
