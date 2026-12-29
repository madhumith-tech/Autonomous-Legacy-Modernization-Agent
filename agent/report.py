"""Read tasks.json and write report.md with each file's issues and status."""
import json
from pathlib import Path

STATUSES = ("passed", "failed", "not_verified", "pending")


def clean_status(status):
    if status in STATUSES:
        return status
    return "pending" if not status else "not_verified"


def make_report(tasks):
    rows = []
    counts = {status: 0 for status in STATUSES}

    for task in tasks:
        status = clean_status(task.get("status"))
        counts[status] += 1
        issues = ", ".join(task.get("issues", [])) or "none"
        rows.append(f"| {task['file']} | {issues} | {status} |")

    lines = [
        "# Modernization Report",
        "",
        "## Summary",
        "",
        f"- Total files: {len(tasks)}",
        *(f"- {status}: {counts[status]}" for status in STATUSES),
        "",
        "## Files",
        "",
        "| File | Issues | Status |",
        "| --- | --- | --- |",
        *(rows or ["| (none) | none | pending |"]),
        "",
        "Note: `not_verified` means no check ran or produced output, so review it by hand.",
        "",
    ]
    return "\n".join(lines)


def write_report(tasks_path="tasks.json", report_path="report.md"):
    tasks_path = Path(tasks_path)
    if not tasks_path.is_file():
        raise FileNotFoundError(f"Tasks file not found: {tasks_path}")
    tasks = json.loads(tasks_path.read_text(encoding="utf-8"))
    report = make_report(tasks)
    Path(report_path).write_text(report, encoding="utf-8")
    return report


if __name__ == "__main__":
    print(write_report())
