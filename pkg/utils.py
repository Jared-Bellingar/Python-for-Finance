"""Shared helper functions - reusable logic that scripts/ entry points import."""

from datetime import datetime
from pathlib import Path

DEFAULT_LOG_PATH = Path(__file__).resolve().parent.parent / "outputs" / "_logs" / "app.log"


def greet(name: str) -> str:
    return f"Hello from {name}"


def log(msg: str, path: Path = DEFAULT_LOG_PATH, print_to_console: bool = True) -> None:
    """Write a timestamped message to a log file, and optionally print it too.

    path defaults to outputs/_logs/app.log - pass a different Path if you want
    a separate log file per script (e.g. log("...", path=Path("outputs/_logs/import.log"))).
    """
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S} {msg}"

    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(line + "\n")

    if print_to_console:
        print(line)
