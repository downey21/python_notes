# CLAUDE.md

## Project Overview
A personal collection of Python code snippets kept as notes / a quick reference
(data wrangling, visualization, analysis). See `README.md`.

- Each topic lives in its own folder with one note file: `NumPy/code_numpy.py`,
  `pandas/code_pandas.py`, `polars/code_polars.py`, `regex/code_regex.py`, `Matplotlib/code_matplotlib.py`, `seaborn/code_seaborn.py`,
  `cvxpy/code_cvxpy.py`, `multiprocessing/code_multiprocessing.py`.
- Note files are **cell-based scripts** (`# %%` markers), meant to be run cell by cell in the
  VS Code / Jupyter interactive window or IPython, not as a pipeline.
  Exception: `multiprocessing/code_multiprocessing.py` (and the multicore part of the cvxpy note)
  must run as a script — process pools cannot use functions defined in an interactive session
  under macOS's "spawn" start method.
- When editing notes: keep existing snippets unless they are broken or deprecated; prefer
  replacing outdated APIs with their current equivalent (with a short comment noting the change)
  over rewriting whole sections.

## Environment Setup
- Use **conda** for all Python environment management.
- Do NOT use the system `python3` directly.
- Prefer **conda-forge** channel over defaults whenever possible.
- Manage dependencies via `environment.yml` (keep it up to date).
- Do not remove packages from `environment.yml` even if no note currently uses them.
- Create and activate the conda environment:
```bash
  conda env create -f environment.yml
  conda activate python-notes
```
- To update the environment after changes to `environment.yml`:
```bash
  conda env update -f environment.yml --prune
```

## environment.yml
Env name `python-notes`, Python 3.12, conda-forge only. Packages are grouped by purpose
(core libs, dimensionality reduction, optimization, visualization, CLI/utils, Jupyter kernel, pip).
Add new packages under the matching group comment. If a pip-only package is ever needed, add:
```yaml
  - pip:
    - <package>
```

## Running Scripts
- All scripts must be run from the **project root** directory.
- File paths in scripts are relative to the project root (e.g., `Matplotlib/fig.pdf`).
- To smoke-test a whole note file without GUI windows:
```bash
  MPLBACKEND=Agg conda run -n python-notes python Matplotlib/code_matplotlib.py
```
  (This may overwrite figures saved by the note, e.g. `Matplotlib/fig.pdf`.)

## Code Style
- All text inside Python files (comments, print statements, docstrings) must be in **English**.
- Figure output format: **PDF only** (no PNG).
- No IPython magics (`%matplotlib ...`) or hard-coded GUI backends (`mpl.use("Qt5Agg")`) as code
  in `.py` files: magics are a SyntaxError in plain Python. Mention them in comments instead.

## Session Continuity
At the start of every session, read `PROGRESS.md` to understand
the current status and context before doing anything else.

When asked to update `PROGRESS.md`, follow this structure:
- If today's date section does not exist, create a new one.
- If today's date section already exists, append a new entry under the same date with a session number (e.g., Session 1, Session 2).

### PROGRESS.md Structure
```markdown
## 2026-05-08 - Session 2
### Work Done
### Current State
### Issues Resolved
### Notes & Warnings

## 2026-05-08 - Session 1
### Work Done
### Current State
### Issues Resolved
### Notes & Warnings

## 2026-05-07
### Work Done
### Current State
### Issues Resolved
### Notes & Warnings
```

### PROGRESS.md Update Policy
- Do **not** update `PROGRESS.md` autonomously at the end of a task.
- Instead, ask the user: *"Work is complete. Would you like me to update PROGRESS.md?"*
- If the user says **no**, skip the update and ask again after the next task is complete.
- If the user says **yes**, update `PROGRESS.md` with **all completed work since the last update**, including any previously skipped tasks.

## Git Workflow
- **Do NOT create a new branch on your own.** Create a branch **only when the user explicitly requests it.**
```bash
  git checkout -b <branch-name>
```
- Branch naming convention: `feature/`, `fix/`, `experiment/` prefixes recommended (e.g., `feature/graph-learning-module`).
- **Do NOT commit, push, or merge on your own.** Stage changes and prepare commit messages if needed, but wait for explicit instruction before proceeding.
- When work on a branch is ready for review, summarize the changes and prompt the user to review before any git operations.

## Notes & Warnings
- seaborn example datasets (`sns.load_dataset`) are downloaded from GitHub on first use (needs internet).
  Available names: `sns.get_dataset_names()` — e.g. there is no `mtcars`; seaborn's `mpg` has
  columns `mpg, cylinders, displacement, horsepower, weight, acceleration, model_year, origin, name`
  (not the R/ggplot2 `mpg` columns).
- Matplotlib style `"seaborn-paper"` was removed in 3.8; use `"seaborn-v0_8-paper"` or `sns.set_theme()`.
- UMAP: install `umap-learn` (not `umap`); import as `import umap`. Setting `random_state`
  disables parallelism. umap-learn 0.6 warns about `compatibility_layout`.
- polars is 2.x (installed 2.2.0): several 1.x APIs are removed or deprecated (e.g.
  `cat.get_categories()` → `dtype.categories` / `unique()`, `cut` → `bin_intervals`).
  Check the installed version's docs rather than 1.x examples. `to_pandas()` needs pyarrow.
- The user's global `.condarc` lists `defaults`; `environment.yml` pins conda-forge, and all
  packages in `python-notes` currently resolve from conda-forge.
