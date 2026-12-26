"""Batch task runner invoked by data/score.py.

Usage:
    python run_tasks.py <tasks.json> <results.json>
"""

from __future__ import annotations

import json
import sys

from agent.core import respond


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python run_tasks.py <tasks.json> <results.json>")

    tasks_path, results_path = sys.argv[1], sys.argv[2]

    with open(tasks_path, encoding="utf-8") as f:
        tasks = json.load(f)

    results = []
    for task in tasks:
        session_id = str(task["id"])
        replies = [respond(session_id, m["user"], m["text"]) for m in task["messages"]]
        results.append({"id": session_id, "replies": replies})

    with open(results_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
