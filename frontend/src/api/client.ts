import type { AlgorithmName, AlgorithmRun, CompareResult, ComplexityInfo, Graph, GraphGenerationConfig, SavedRunSummary, ShorRun } from "../types";

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json", ...init?.headers },
    ...init,
  });
  if (!response.ok) {
    const message = await response.text();
    throw new Error(message || `Request failed: ${response.status}`);
  }
  if (response.status === 204) {
    return undefined as T;
  }
  return response.json() as Promise<T>;
}

export function generateGraph(config: GraphGenerationConfig): Promise<Graph> {
  return request<Graph>("/api/graphs/generate", { method: "POST", body: JSON.stringify(config) });
}

export async function runAlgorithm(params: {
  algorithm: AlgorithmName;
  graph: Graph;
  start_node: string;
  goal_node: string;
  graph_config?: GraphGenerationConfig;
  save?: boolean;
}): Promise<AlgorithmRun> {
  const payload = await request<{ run: AlgorithmRun }>("/api/algorithms/run", {
    method: "POST",
    body: JSON.stringify(params),
  });
  return payload.run;
}

export function compareAlgorithms(params: {
  algorithms: AlgorithmName[];
  graph: Graph;
  start_node: string;
  goal_node: string;
  graph_config?: GraphGenerationConfig;
  save?: boolean;
}): Promise<CompareResult[]> {
  return request<CompareResult[]>("/api/algorithms/compare", { method: "POST", body: JSON.stringify(params) });
}

export function getComplexities(): Promise<ComplexityInfo[]> {
  return request<ComplexityInfo[]>("/api/algorithms/complexities");
}

export function getRuns(): Promise<SavedRunSummary[]> {
  return request<SavedRunSummary[]>("/api/runs");
}

export function getRun(id: number): Promise<AlgorithmRun> {
  return request<AlgorithmRun>(`/api/runs/${id}`);
}

export function deleteRun(id: number): Promise<void> {
  return request<void>(`/api/runs/${id}`, { method: "DELETE" });
}

export async function runShor(params: { n: number; base?: number | null; seed?: number | null }): Promise<ShorRun> {
  const payload = await request<{ run: ShorRun }>("/api/algorithms/shor", {
    method: "POST",
    body: JSON.stringify(params),
  });
  return payload.run;
}
