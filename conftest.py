import sys
from pathlib import Path


def pytest_collect_file(file_path: Path):
    if file_path.name.startswith("test_") and file_path.suffix == ".py":
        sys.path.insert(0, str(file_path.parent))
