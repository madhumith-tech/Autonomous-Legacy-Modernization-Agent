import pytest

from agent.report import make_report, write_report


def test_report_shows_file_and_status():
    tasks = [{"file": "utils.py", "issues": ["unicode"], "status": "passed"}]
    report = make_report(tasks)
    assert "| utils.py | unicode | passed |" in report
    assert "- passed: 1" in report


def test_unknown_status_is_never_passed():
    report = make_report([{"file": "a.py", "status": "unknown"}])
    assert "| a.py | none | not_verified |" in report


def test_writes_report_file(tmp_path):
    tasks_file = tmp_path / "tasks.json"
    tasks_file.write_text('[{"file": "a.py"}]')
    text = write_report(tasks_file, tmp_path / "report.md")
    assert (tmp_path / "report.md").read_text() == text


def test_missing_tasks_file_gives_error(tmp_path):
    with pytest.raises(FileNotFoundError):
        write_report(tmp_path / "missing.json", tmp_path / "report.md")
