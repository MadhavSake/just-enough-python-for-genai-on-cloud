# Shared by the solutions: let them import the project's modules from the parent folder.
import sys
from pathlib import Path

PROJECT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT))


def config_path() -> Path:
    """--config other.yaml, or the project's config.yaml"""
    if "--config" in sys.argv:
        return Path(sys.argv[sys.argv.index("--config") + 1])
    return PROJECT / "config.yaml"
