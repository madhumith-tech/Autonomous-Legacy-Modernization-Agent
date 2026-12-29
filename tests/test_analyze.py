from agent.analyze import find_imports, find_issues


def test_finds_old_code():
    code = 'try:\n    print "hi"\nexcept ValueError, e:\n    pass\n'
    assert find_issues(code) == ["print", "old_except"]


def test_ignores_strings_and_comments():
    assert find_issues('x = "a/b"  # don\'t use unicode\n') == []


def test_finds_local_imports_only():
    code = "import os\nfrom utils import average\n"
    assert find_imports(code, {"utils"}) == ["utils.py"]
