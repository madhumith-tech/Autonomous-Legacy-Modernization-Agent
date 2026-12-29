"""Spot local imports and Python 2 patterns by reading code as text."""
import re
from pathlib import Path

from agent.ingest import find_files

# Each issue name has a pattern that finds it
PATTERNS = {
    "print": r"^\s*print\b(?!\s*\()",
    "integer_division": r"(?<!/)/(?!/)",  # "possible": check by hand
    "unicode": r"\bunicode\b|\bbasestring\b|\bu\"\"",
    "iteritems": r"\.iter(items|keys|values)\(",
    "old_except": r"^\s*except\s+[\w.]+\s*,",
}

# Matches strings and comments, so we can ignore what is inside them
TEXT = r'"""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'|"(\\.|[^"\\\n])*"|\'(\\.|[^\'\\\n])*\'|#.*'


def remove_text(code):
    return re.sub(TEXT, lambda m: "" if m[0].startswith("#") else '""', code)


def find_issues(code):
    code = remove_text(code)
    return [name for name, pattern in PATTERNS.items()
            if re.search(pattern, code, re.MULTILINE)]


def find_imports(code, local_names):
    code = remove_text(code)
    found = set()
    for a, b in re.findall(r"^\s*(?:from\s+(\w+)\s+import|import\s+([\w ,]+))",
                           code, re.MULTILINE):
        for part in (a or b).split(","):
            words = part.split()
            if words and words[0] in local_names:
                found.add(words[0] + ".py")
    return sorted(found)


def analyze(folder):
    files = find_files(folder)
    local_names = {path.stem for path in files}
    results = []
    for path in files:
        code = path.read_text(encoding="utf-8", errors="replace")
        results.append({
            "file": path.name,
            "imports": find_imports(code, local_names),
            "issues": find_issues(code),
        })
    return results


if __name__ == "__main__":
    for result in analyze("sample_repo"):
        print(result)
