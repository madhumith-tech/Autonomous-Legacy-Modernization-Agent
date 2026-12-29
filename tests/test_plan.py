import pytest

from agent.plan import make_tasks


def test_dependency_comes_first():
    results = [
        {"file": "a.py", "imports": ["b.py"], "issues": []},
        {"file": "b.py", "imports": [], "issues": []},
    ]
    tasks = make_tasks(results)
    assert [t["file"] for t in tasks] == ["b.py", "a.py"]
    assert tasks[1]["depends_on"] == [1]


def test_circular_imports_give_an_error():
    results = [
        {"file": "a.py", "imports": ["b.py"], "issues": []},
        {"file": "b.py", "imports": ["a.py"], "issues": []},
    ]
    with pytest.raises(ValueError):
        make_tasks(results)
