# PROGRESS

## 2026-12-22 - Session 4
### Work Done
- New note `regex/code_regex.py` (cell-based; results shown inline as `# -> value`):
  - Header cheat sheet of regex syntax; note on Unicode-aware `\w` / `\d` vs `re.ASCII`.
  - `re`: raw strings, `search` / `match` / `fullmatch`, `findall` / `finditer`, groups (named,
    optional, backreference), `sub` / `subn` (incl. function replacement), `split`, greedy vs.
    lazy, lookahead / lookbehind, flags, `compile` + `VERBOSE`, `escape`, Hangul range.
  - Common patterns (numbers, email, URL, file name), pandas `.str` methods, polars `.str`
    methods, pitfalls (catastrophic backtracking, `$` before a trailing newline).
- `README.md`: regex row in Contents table.
- `CLAUDE.md`: regex in folder list.

### Current State
- `regex/code_regex.py` runs end-to-end from the project root with exit 0 and no warnings
  (`python -W error`); it writes no files.
- All 63 `# ->` comments were compared with the actual `repr` of each expression and match.
- No environment changes (`re` is in the standard library; pandas / polars already installed).
- Nothing committed; `regex/` is new and untracked.

### Issues Resolved
- One expected-result comment (`re.sub` with `count=2`) was wrong; found by the check and fixed.

### Notes & Warnings
- The `# ->` check was a temporary script outside the repo; re-check these comments when editing
  the examples.
- polars uses the Rust regex engine: no lookaround or backreferences in patterns, and replacement
  groups are written `${1}`, not `\1`.
- Korean characters in the note are written as `\uXXXX` escapes to keep the file text in English.

## 2026-12-22 - Session 3
### Work Done
- New note `polars/code_polars.py` (cell-based, sections mirror `pandas/code_pandas.py`):
  - Header on key differences from pandas (no index, expressions/contexts, null vs NaN, lazy API).
  - Series, DataFrame inspection (`schema`, `glimpse`), positional indexing (`row`, `item`,
    `slice`, `with_row_index`), `filter` (multiple predicates, `is_between`, `df.sql`), `sort` /
    `top_k`, `select` + selectors (`cs.*`, regex `pl.col`), rename / relocate, `with_columns`,
    `when/then/otherwise`, `bin_intervals`, CSV / Parquet I/O (`polars/test.csv`,
    `polars/test.parquet`), lazy API (`scan_csv`, `explain`, `collect`), `unpivot` / `pivot`,
    `Categorical` / `Enum`, crosstab via `group_by().len().pivot()`, joins (incl. `full` +
    `coalesce`, `anti`), concat (`vertical` / `diagonal` / `horizontal`), `to_dummies`, unique,
    null vs NaN, `cast(strict=False)`, null handling, strings / dates, `group_by().agg`,
    window functions (`over`), pandas / NumPy interop.
- `environment.yml`: added `polars` and `pyarrow` (needed by `to_pandas()`; also Arrow-backed
  strings in pandas 3); installed with `conda env update --prune`.
- `README.md`: polars row in Contents table; polars / pyarrow in main packages.
- `CLAUDE.md`: polars in folder list; Notes & Warnings on polars 2.x API changes and pyarrow.

### Current State
- `polars/code_polars.py` runs end-to-end with exit 0 (from a scratch directory); the only warning
  is the intentional `PolarsInefficientMapWarning` in the `map_elements` example (commented).
- pandas note re-run after installing pyarrow: exit 0, no warnings.
- Environment additions: polars 2.2.0, pyarrow 26.0.1.
- Nothing committed; `polars/` is new and untracked.

### Issues Resolved
- Note was first written against polars 1.x; on polars 2.2.0 `cat.get_categories()` was removed
  (→ `dtype.categories` / `unique()`) and `cut` is deprecated (→ `bin_intervals`, experimental).
- `to_pandas()` failed without pyarrow → added pyarrow.
- Crosstab column/row order was non-deterministic → sort before pivot.

### Notes & Warnings
- Running the polars note from the project root creates `polars/test.csv` and
  `polars/test.parquet` (decide whether to track or ignore them).
- `bin_intervals` is marked experimental in polars 2.x and may change.
- pyarrow was added beyond the explicit request (polars only); remove if not wanted.

## 2026-12-22 - Session 2
### Work Done
- `README.md`: added Contents table (folder / note / topics), Setup (conda env create/update,
  main packages) and Usage (cell-based notes, project-root paths, PDF output, seaborn dataset
  download, headless run command, multiprocessing must run as a script).
- `NumPy/code_numpy.py`:
  - `# %%` cells, English comments, save path `NumPy/x.npy`.
  - NumPy 2.x fixes: `np.NINF` → `-np.inf`, `ndarray.itemset` → indexing.
  - Spearman example fixed (used `np.argsort`, which returns sort indices, not ranks) →
    `sp.stats.rankdata`; explained `ddof=0` vs `ddof=1` for `std` / `var` / `np.cov`.
  - Added: round-half-to-even note, `rng.integers` / `choice` / `permutation`, `np.allclose`,
    `np.stack`, `np.where`, `return_counts`, `np.full`, broadcasting / `np.newaxis`, `np.sort` /
    `argsort`, `np.linalg.solve`, `eigh`, named-tuple results of `svd` / `eig`.
- `pandas/code_pandas.py`:
  - `# %%` cells, English comments, paths `pandas/test.*`; header note on pandas 3
    (Copy-on-Write, default `str` dtype).
  - Removed the Korean library descriptions at the top (scikit-learn, Statsmodels, Matplotlib,
    seaborn), which were unrelated to pandas (recoverable from git).
  - pandas 3 fix: `np.issubdtype(x.dtype, np.number)` → `pd.api.types.is_numeric_dtype(x)`.
  - `~True` commented out with explanation (deprecated since Python 3.12); `read_csv` example uses
    `dtype={"A": str}` + `converters={"B": int}` to avoid a ParserWarning.
  - Added: `.to_numpy()`, `Series.map`, `.loc[lambda ...]` chaining, `query("@var")`,
    `nlargest`, `filter`, `select_dtypes`, `add_prefix`, `pivot_table`, `merge(indicator=True)`,
    `ignore_index`, `nunique`, `to_numeric(errors="coerce")`, `assign` with callables,
    `np.where` / `pd.cut`, `fillna` dict, named aggregation, `transform`, `apply` returning a Series.
- `cvxpy/code_cvxpy.py`:
  - `# %%` cells, English comments, paths `cvxpy/fig1.pdf`, `cvxpy/fig2.pdf`.
  - Same backend / style fixes as Matplotlib; `text.usetex` commented out (no LaTeX installed),
    `mathtext.fontset = "cm"` instead; `layout="constrained"`.
  - Added: `cp.installed_solvers()`, `np.linalg.lstsq`, `prob.is_dpp()`, `with mp.Pool(...)`,
    single `plot` call for coefficient paths, caveats on spawn / interactive sessions.
- `multiprocessing/code_multiprocessing.py`:
  - English comments, section markers, header caveats (start methods, `__main__` guard,
    interactive sessions, processes vs. threads). Original four sections kept.
  - Added: `with mp.Pool()` + `chunksize`, `functools.partial`, `imap` / `imap_unordered` with
    tqdm, `ProcessPoolExecutor` (`map`, `submit` + `as_completed`), `ThreadPoolExecutor`.
- `CLAUDE.md`: noted that the multiprocessing note (and the cvxpy multicore part) must run as a script.

### Current State
- All six note files are modernized; no Korean text left in any `.py` file.
- NumPy, pandas, cvxpy notes run end-to-end with exit 0 and no warnings from note code
  (headless, from a scratch directory so tracked `x.npy`, `test.csv`, `test.pkl` were not overwritten).
- Multiprocessing note runs as a script from the project root with correct output
  (ThreadPoolExecutor demo: ~0.21 s vs ~1.6 s sequential).
- Environment: NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, cvxpy 1.9.4
  (solvers: CLARABEL, SCS, SCIPY, HIGHS, OSQP).
- Nothing committed; `CLAUDE.md`, `PROGRESS.md`, `environment.yml` untracked, all other edits unstaged.

### Issues Resolved
- NumPy note crashed at `np.NINF` (removed in NumPy 2.0); `itemset` also removed.
- pandas note crashed at `np.issubdtype` on pandas 3's `str` dtype.
- Incorrect Spearman correlation via `np.argsort`.
- cvxpy note required LaTeX (`text.usetex = True`), which is not installed.

### Notes & Warnings
- The cvxpy multicore section re-imports the whole file in each worker under macOS "spawn",
  so the earlier sequential LASSO sweep re-runs in workers (correct but wasteful); left as is to
  avoid restructuring the note.
- Running the notes from the project root overwrites tracked outputs: `NumPy/x.npy`,
  `pandas/test.csv`, `pandas/test.pkl`, `Matplotlib/fig.pdf`; cvxpy creates `cvxpy/fig1.pdf`,
  `cvxpy/fig2.pdf` (not tracked).

## 2026-12-22 - Session 1
### Work Done
- `environment.yml`: filled in the draft — env name `python-notes`, Python 3.12, conda-forge only.
  Kept all user-listed packages; added `umap-learn` (dimensionality reduction) and `cvxpy`
  (used by `cvxpy/code_cvxpy.py`).
- Created the `python-notes` conda environment (Python 3.12.16, matplotlib 3.11.2, seaborn 0.13.2,
  scikit-learn 1.10.0, umap-learn 0.6.1, cvxpy 1.9.4; all 155 packages from conda-forge).
- `CLAUDE.md`: added project overview and folder layout, cell-based (`# %%`) note convention,
  actual environment.yml description (replaced template that referenced a non-existent
  `requirements.txt` and the `defaults` channel), smoke-test command, code-style rule against
  IPython magics / hard-coded GUI backends in `.py` files, and Notes & Warnings.
- `Matplotlib/code_matplotlib.py`:
  - Added `# %%` cell markers per section; translated Korean comments to English.
  - Modernized APIs: `layout="constrained"`, `mpl.colormaps[...]`, boxplot `tick_labels` /
    `orientation`, vectorized jitter, `savefig` path relative to project root (`Matplotlib/fig.pdf`).
  - Added: `subplot_mosaic`, `bar_label`, outside figure legend, scatter + colorbar.
  - Added PCA / t-SNE / UMAP on sklearn `load_digits` (1x3 comparison plot with
    `legend_elements`) and a PCA cumulative explained-variance plot.
- `seaborn/code_seaborn.py`:
  - Added `# %%` cell markers; `errorbar=` in bar catplot.
  - Added: axes-level plots with `ax=`, `sns.move_legend`, correlation heatmap,
    `seaborn.objects` example.
  - Added PCA / t-SNE / UMAP on penguins (long-format DataFrame + `relplot(col="method")`),
    PCA explained-variance bar plot, loadings heatmap, PC pairplot.

### Current State
- Both note files run end-to-end with exit code 0 under
  `MPLBACKEND=Agg conda run -n python-notes python <file>` (tested from a scratch directory so the
  tracked `Matplotlib/fig.pdf` was not overwritten).
- Remaining warnings come from library internals (seaborn/pandas/umap), not from note code.
- Not yet reviewed/modernized: `NumPy/`, `pandas/`, `cvxpy/`, `multiprocessing/` notes.
- Nothing committed; `CLAUDE.md`, `PROGRESS.md`, `environment.yml` are still untracked.

### Issues Resolved
- `plt.style.use("seaborn-paper")` fails on Matplotlib >= 3.8 → `"seaborn-v0_8-paper"`
  (seaborn file uses `sns.set_theme`).
- `%matplotlib qt` / `%matplotlib inline` are SyntaxErrors in `.py` files; `mpl.use("Qt5Agg")`
  needs PyQt5 → moved to comments explaining backend choice.
- `sns.load_dataset('mtcars')` does not exist → replaced with seaborn `mpg` (`weight`, `mpg`).
- Grouped boxplot used R/ggplot2 `mpg` columns (`class`, `hwy`, `drv`) absent in seaborn's `mpg`
  → `cylinders` / `mpg` / `origin`.
- `regplot` drawn on top of `plt.scatter` duplicated points → `scatter=False`.

### Notes & Warnings
- Global `.condarc` lists `defaults`; the first `conda env create` attempt hit a transient network
  error against repo.anaconda.com, the retry succeeded.
- seaborn datasets are downloaded on first use (internet required).
- umap-learn 0.6 emits a `compatibility_layout` FutureWarning; explained in a comment, not set.
- Running a whole note file at once triggers "More than 20 figures" warning; harmless for
  cell-by-cell use.
- Running `Matplotlib/code_matplotlib.py` from the project root overwrites `Matplotlib/fig.pdf`.
