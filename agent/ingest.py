"""Find the Python 2 files we need to convert."""
from pathlib import Path


def find_files(folder):
    folder = Path(folder)
    if not folder.is_dir():
        raise FileNotFoundError(f"Folder not found: {folder}")
    files = []
    for path in folder.rglob("*.py"):  # also looks in subfolders
        if not path.name.startswith("check_"):  # check files are tests
            files.append(path)
    return sorted(files)


if __name__ == "__main__":
    for file in find_files("sample_repo"):
        print(file)
