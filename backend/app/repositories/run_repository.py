from __future__ import annotations

import json
import sqlite3
from datetime import datetime
from pathlib import Path

from app.models.run import AlgorithmRun, SavedRunSummary

DB_PATH = Path(__file__).resolve().parents[2] / "graph_runs.sqlite3"


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                algorithm TEXT NOT NULL,
                start_node TEXT NOT NULL,
                goal_node TEXT NOT NULL,
                metrics TEXT NOT NULL,
                graph_config TEXT,
                graph TEXT NOT NULL,
                steps TEXT NOT NULL,
                final_path TEXT,
                created_at TEXT NOT NULL
            )
            """
        )


def save_run(run: AlgorithmRun) -> AlgorithmRun:
    init_db()
    created_at = datetime.utcnow()
    final_path = run.steps[-1].final_path if run.steps else []
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            """
            INSERT INTO runs (algorithm, start_node, goal_node, metrics, graph_config, graph, steps, final_path, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                run.algorithm,
                run.start_node,
                run.goal_node,
                run.metrics.model_dump_json(),
                run.graph_config.model_dump_json() if run.graph_config else None,
                run.graph.model_dump_json(),
                json.dumps([step.model_dump(mode="json") for step in run.steps]),
                json.dumps(final_path),
                created_at.isoformat(),
            ),
        )
        run.id = cursor.lastrowid
        run.created_at = created_at
    return run


def list_runs() -> list[SavedRunSummary]:
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, algorithm, start_node, goal_node, metrics, created_at FROM runs ORDER BY created_at DESC"
        ).fetchall()
    return [
        SavedRunSummary(
            id=row["id"],
            algorithm=row["algorithm"],
            start_node=row["start_node"],
            goal_node=row["goal_node"],
            metrics=json.loads(row["metrics"]),
            created_at=datetime.fromisoformat(row["created_at"]),
        )
        for row in rows
    ]


def get_run(run_id: int) -> AlgorithmRun | None:
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("SELECT * FROM runs WHERE id = ?", (run_id,)).fetchone()
    if row is None:
        return None
    payload = {
        "id": row["id"],
        "algorithm": row["algorithm"],
        "graph": json.loads(row["graph"]),
        "graph_config": json.loads(row["graph_config"]) if row["graph_config"] else None,
        "start_node": row["start_node"],
        "goal_node": row["goal_node"],
        "steps": json.loads(row["steps"]),
        "metrics": json.loads(row["metrics"]),
        "created_at": datetime.fromisoformat(row["created_at"]),
    }
    return AlgorithmRun.model_validate(payload)


def delete_run(run_id: int) -> bool:
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("DELETE FROM runs WHERE id = ?", (run_id,))
    return cursor.rowcount > 0
