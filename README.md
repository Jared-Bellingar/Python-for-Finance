# py-template

Personal starter template for new Python projects. Managed with [uv](https://github.com/astral-sh/uv).
Flat layout: `pkg/` for shared/importable logic, `scripts/` for things you actually run.

## New Repo Setup

Steps to turn this template into a fresh, working repo of its own:

```powershell
# 1. Unzip and move it to wherever you keep repos, e.g.:
Move-Item py-template C:\Users\<you>\repos\my-new-project

# 2. Open a terminal (Ctrl+Shift+` in VS Code, or a plain PowerShell window)
cd C:\Users\<you>\repos\my-new-project

# 3. Create the venv and install dev deps
uv sync --all-extras

# 4. Turn the folder into a git repo and make the first commit
git init
git add .
git commit -m "Initial commit"
```

**Before pushing** - `git push` does not create a repo on GitHub for you. You need an empty repo waiting on GitHub's side first:

5. On github.com, click **New repository**, give it a name, and pick Public/Private. Leave **"Initialize this repository with a README"** *unchecked* - since you already have local commits from step 4, if GitHub also creates a README on its end, the two histories don't line up and your first push gets rejected until you merge them. Only once that empty repo exists locally can the next step succeed:

```powershell
git remote add origin https://github.com/<you>/my-new-project.git
git branch -M main
git push -u origin main
```

6. Then, on the GitHub website: open that same repo's **Settings** tab and check **Template repository**. This is a GitHub-side setting only - there's no git command for it, has to be done in the UI. From then on, that repo shows a green **Use this template** button, and any project created from it starts pre-wired with everything below.

**Rename the placeholders** (optional - nothing breaks if you skip this, it's just tidiness):

`pkg/` is just a folder name; Python doesn't care what it's called, and nothing about `uv sync` or running scripts requires renaming it. The only reason to rename it is that "pkg" isn't a very descriptive name once you have five projects all called that - it's for your own clarity months later, not a functional requirement. If you do want to:

1. Rename `pkg/` to your actual package name.
2. Update `packages = ["pkg"]` in `pyproject.toml` to match.
3. Update the import in `scripts/example.py` (`from pkg.utils import` → `from <yourpkg>.utils import`, etc.) - intra-package imports within `pkg/` itself use relative imports and don't need updating.
4. Update `name` and `description` in `pyproject.toml`.
5. Update this README's title and description.
6. Pick a new title bar / status bar color in `.vscode/settings.json` (see **Repo color** below) so this repo is visually distinct from others.

## First-time setup after cloning (subsequent machines)

If you're pulling an already-existing repo made from this template onto a new machine, rather than creating it fresh:

```powershell
uv sync --all-extras
```

This creates `.venv/` and installs `ruff`. Open the folder in VS Code -
the integrated terminal will auto-activate `.venv` (see `.vscode/settings.json`), as long as VS Code has this workspace's interpreter selected - run `Ctrl+Shift+P` → "Python: Select Interpreter" → `.venv` once if it doesn't pick it up automatically.

## Repo color

`.vscode/settings.json` sets a title bar / status bar color so open windows are easy
to tell apart. Change the hex codes per repo. Suggested swatches:

| Color   | Hex       |
|---------|-----------|
| Slate   | `#2E4057` |
| Forest  | `#2F4538` |
| Wine    | `#4A2E3D` |
| Ochre   | `#5C4A1F` |
| Slate blue | `#33415C` |

## Structure

```
py-template/
  .vscode/
    settings.json           # venv auto-activation + which env to activate, per-repo color, editor prefs
  pkg/
    __init__.py             # marks the folder as an importable Python package (can stay empty)
    config.py               # example shared constants/config
    utils.py                # example shared helper functions, including log()
  scripts/
    example.py              # example entry point, run with `uv run scripts/example.py`
  outputs/
    _logs/                  # log files written by log() - folder tracked via .gitkeep, *.log files gitignored
  pyproject.toml            # project metadata + dependencies, read by uv for install/sync/run
  .python-version           # pins the Python version uv uses for this project (3.12)
  .gitignore                # keeps .venv/, caches, build artifacts, and log files out of git
  README.md                 # this file
```

No general-purpose `inputs/`/full `outputs/` data folders by default - those are specific to projects that read a data file and write a result, and not every project needs that shape. `outputs/_logs/` is the one exception, since logging is close to universal enough to be worth keeping - see **Logging** below. Add a broader `inputs/`/`outputs/` per-project if a given project's data flow calls for it.

No `tests/`/pytest included right now either - dropped for the moment since it's not something you're using yet. Easy to add back later (`uv add --dev pytest`, then a `tests/` folder) if a project ever gets complex enough to want automated tests.

## Logging

`pkg/utils.py` includes a plain `log(msg, path, print_to_console)` function - not a `logging.Logger` object, deliberately. It writes a timestamped line to a file and (by default) prints it too:

```python
from pkg.utils import log

log("starting up")                                          # writes to outputs/_logs/app.log + prints
log("quieter note", print_to_console=False)                   # file only
log("separate file", path=Path("outputs/_logs/import.log"))    # different log file
```

It creates `outputs/_logs/` if it doesn't exist yet. This is intentionally simpler than Python's standard `logging` module (no logger objects, no handlers to configure) - it trades away log levels and per-module loggers for something you can read and modify in ten seconds. If a project outgrows this (needs log levels, structured logging, multiple handlers), swap in the standard `logging` module for that project specifically rather than complicating this template's default.

## Common commands

```powershell
uv sync                       # install/update deps into .venv
uv add <package>               # add a dependency
uv run scripts/example.py      # run the example entry point
uv run ruff check .             # lint
```
