"""Write tasks.json, with dependencies listed first."""
import json
from pathlib import Path

from agent.analyze import analyze


def make_tasks(results):
    waiting = {r["file"]: r for r in results}
    ids = {}  # file name -> task id
    tasks = []
    while waiting:
        # Files whose imports are all planned already
        ready = [name for name, r in waiting.items()
                 if all(i in ids for i in r["imports"])]
        if not ready:
            raise ValueError(f"Files import each other: {sorted(waiting)}")
        for name in sorted(ready):
            r = waiting.pop(name)
            ids[name] = len(tasks) + 1
            tasks.append({
                "id": ids[name],
                "file": name,
                "depends_on": [ids[i] for i in r["imports"]],
                "issues": r["issues"],
                "business_rules": [],
                "status": "pending",
            })
    return tasks


if __name__ == "__main__":
    tasks = make_tasks(analyze("sample_repo"))
    Path("tasks.json").write_text(json.dumps(tasks, indent=2))
    print(Path("tasks.json").read_text())
