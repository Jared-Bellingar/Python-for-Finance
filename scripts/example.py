"""Example entry point script - run with `uv run scripts/example.py`.

Entry-point scripts live here and import shared logic from pkg/. This file
itself isn't part of the installable package - it's something you run
directly, not something other code imports.
"""

from pkg.config import DEFAULT_NAME
from pkg.utils import greet, log

if __name__ == "__main__":
    log(greet(DEFAULT_NAME))
