import json
import sys
from agent.core import respond

tasks_path = sys.argv[1]
results_path = sys.argv[2]

with open(tasks_path, encoding="utf-8") as f:
    tasks = json.load(f)

results = []
for task in tasks:
    replies = [respond(task["id"], m["user"], m["text"]) for m in task["messages"]]
    results.append({"id": task["id"], "replies": replies})

with open(results_path, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)  