from agent.ingest import find_files


def test_finds_code_but_skips_checks(tmp_path):
    (tmp_path / "billing.py").write_text("")
    (tmp_path / "check_billing.py").write_text("")
    (tmp_path / "notes.txt").write_text("")
    names = [file.name for file in find_files(tmp_path)]
    assert names == ["billing.py"]
