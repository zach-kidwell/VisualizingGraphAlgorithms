# Visualizing Graph Algorithms

An interactive full-stack web app for generating graphs, running search/pathfinding algorithms, and replaying every algorithm decision as a visual trace.

## Why It Matters

This project demonstrates computer science fundamentals and production-oriented full-stack engineering in one place: graph data structures, reusable algorithm runners, step-by-step visualization state, metrics collection, API design, database persistence, frontend playback controls, and side-by-side algorithm comparison.

## Tech Stack

- Frontend: React, TypeScript, Tailwind CSS, Cytoscape.js
- Backend: Python, FastAPI, Pydantic
- Persistence: SQLite
- Testing: Pytest, Vitest, React Testing Library
- Deployment: Docker Compose

## Features

- Generate reproducible random graphs from node count, edge density, direction, weights, and seed.
- Generate grid/maze-style graphs with configurable dimensions and wall density.
- Run BFS, DFS, UCS/Dijkstra, Greedy Best-First Search, A*, and Grover's algorithm.
- Simulate Shor's algorithm for small integer factorization examples.
- Step forward, step backward, play, pause, reset, and adjust animation speed.
- Visualize start, goal, current node, frontier, explored nodes, considered edges, and final path.
- Track nodes expanded, edges checked, path length, path cost, steps, runtime, max frontier size, and success.
- Compare algorithms on the same graph and highlight fastest runtime, lowest cost, fewest expansions, and optimal paths.
- Persist saved runs in SQLite and review/delete prior results.
- Include a complexity comparison table with accurate theoretical tradeoffs.

## Architecture

```text
backend/
  app/
    main.py
    routers/
      graphs.py
      algorithms.py
      runs.py
    services/
      graph_generator.py
      algorithm_runner.py
      metrics_service.py
    algorithms/
      bfs.py
      dfs.py
      ucs.py
      greedy_best_first.py
      astar.py
    models/
      graph.py
      run.py
    schemas/
    repositories/
      run_repository.py
    tests/

frontend/
  src/
    api/
    components/
    hooks/
    pages/
    types/
    utils/
```

The backend owns graph generation, algorithm execution, trace generation, metrics, and persistence. The frontend consumes typed API responses and renders the trace without reimplementing algorithm logic.

## API

- `POST /api/graphs/generate` creates a random or grid graph.
- `POST /api/algorithms/run` runs one algorithm and returns all visualization steps.
- `POST /api/algorithms/compare` runs multiple algorithms on the same graph.
- `POST /api/algorithms/shor` simulates Shor's factoring flow for a small integer.
- `GET /api/algorithms/complexities` returns complexity reference data.
- `GET /api/runs` lists saved run summaries.
- `GET /api/runs/{id}` returns one saved run.
- `DELETE /api/runs/{id}` deletes one saved run.

## Setup

Backend:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend:

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`. The API runs on `http://localhost:8000`.

## Docker

```powershell
docker compose up --build
```

## Render Deployment

This repo includes a root-level `render.yaml` Blueprint. In Render, choose Blueprint deployment from `zach-kidwell/VisualizingGraphAlgorithms` on the `main` branch and leave the Blueprint path as `render.yaml`.

The Blueprint creates:

- `visualizing-graph-algorithms-api`: FastAPI web service
- `visualizing-graph-algorithms`: static React site

The static site receives `VITE_API_BASE_URL` from the API service's Render URL, and the backend allows localhost plus Render `onrender.com` origins for CORS.

## Testing

```powershell
cd backend
pytest

cd ../frontend
npm test
```

## Algorithm Notes

- BFS is complete and optimal for unweighted shortest paths.
- DFS is useful for reachability and deep traversal but is not optimal.
- UCS/Dijkstra is optimal with nonnegative edge weights.
- Greedy Best-First Search uses Euclidean distance to move toward the goal quickly but is not guaranteed optimal.
- A* combines path cost and Euclidean heuristic and is optimal when the heuristic is admissible and consistent.
- Grover's algorithm treats the graph nodes as an unstructured search space and uses the selected goal node as the marked item. The visualization shows oracle/diffusion iterations rather than edge traversal.
- Shor's algorithm factors integers by reducing factoring to period finding. This app simulates the control flow and period-finding result classically for small inputs; it is educational, not a real quantum circuit execution engine.

## Future Improvements

- Add a custom graph editor with drag-to-connect edges.
- Add import/export for graph JSON.
- Add charted frontier growth over time.
- Add PostgreSQL persistence for production deployment.
- Add authentication and shareable saved runs.

## Resume Bullets

- Implemented BFS, DFS, UCS/Dijkstra, Greedy Best-First Search, A*, Grover's algorithm, and a Shor's algorithm simulator in a FastAPI backend that emits step-by-step traces for interactive visualization.
- Built a React + TypeScript algorithm visualization engine with Cytoscape.js, playback controls, frontier/explored/path coloring, and metrics panels for nodes expanded, path cost, runtime, and frontier size.
- Designed a full-stack architecture with typed Pydantic models, reusable algorithm services, SQLite run persistence, Docker Compose deployment, and side-by-side algorithm comparison.
