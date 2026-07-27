# {repo-name} — CLAUDE.md

{One-line description of what this project does.}

---

## Package Manager

Always use **uv**. Do not use `pip` directly.

```bash
uv sync --all-extras        # create .venv + install deps (first time, or after pulling changes)
uv add <package>              # add a dependency
uv run scripts/example.py      # run scripts
```

---

## Repo Structure

```
scripts/    Entry-point scripts you actually run - thin, import from pkg/
pkg/        Shared package (business logic, helpers, config) - rename on clone
  config.py   Shared constants/config
  utils.py    Shared helpers, including log()
outputs/
  _logs/    Log files written by log() - gitignored contents, folder itself tracked
```

No `tests/`/pytest here currently and no general `inputs/`/`outputs/` data
folders - those are added per-project if a specific project actually needs
them, not part of the default shape.

**On clone (optional, not required):** renaming `pkg/` doesn't fix anything
broken - nothing about `uv sync` or running scripts requires it. It's purely
for readability once there are several projects all technically named "pkg."
If renaming: update `packages = ["pkg"]` in `pyproject.toml`, the import in
`scripts/example.py` (`from pkg.` → `from {yourpkg}.`), and `name`/
`description` in `pyproject.toml`. Intra-package imports inside `pkg/` itself
use relative imports and don't need updating.

Scripts should stay thin - business logic lives in `pkg/`, not in `scripts/`.

---

## Logging

`pkg/utils.py` has a plain `log(msg, path, print_to_console)` function -
not a `logging.Logger` object. Writes a timestamped line to a file (default
`outputs/_logs/app.log`) and prints it by default. No handlers or logger
instances to configure. If a project outgrows this (log levels, structured
logging), swap in the standard `logging` module for that project specifically
rather than complicating this default.

---

## Editor Setup

Global VS Code setting (`python.terminal.activateEnvironment`, set once,
applies everywhere) auto-activates whatever `.venv` this repo's
`.vscode/settings.json` points at via `python.defaultInterpreterPath`. Both
have to be true for auto-activation to work - the global one turns on
auto-activation in general, the per-repo one decides which environment.
