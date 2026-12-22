# Python Notes

A curated collection of essential Python code snippets and examples.  
This repository is designed as a quick reference and learning resource for data wrangling, visualization, and analysis in Python.

## Contents

| Folder | Note | Topics |
| --- | --- | --- |
| `NumPy/` | `code_numpy.py` | constants, random numbers (`default_rng`), quantiles, ndarray creation, concatenate / stack, filtering, unique, norms, copy, sort, diag |
| `pandas/` | `code_pandas.py` | Series / DataFrame, filter / select / rename / relocate, CSV & pickle I/O, dtypes, melt / pivot, crosstab, merge / concat, dummies, NaN handling, mutate, summarise |
| `polars/` | `code_polars.py` | same sections as the pandas note in polars style: expressions, selectors, `with_columns` / `when-then-otherwise`, `group_by().agg`, window functions (`over`), joins, unpivot / pivot, CSV & Parquet I/O, lazy API (`scan_csv`, `explain`, `collect`), pandas interop |
| `regex/` | `code_regex.py` | regular expressions with `re`: search / match / fullmatch, findall / finditer, groups, sub, split, greedy vs. lazy, lookaround, flags, compile / escape, common patterns; pandas & polars string methods |
| `Matplotlib/` | `code_matplotlib.py` | OO vs. pyplot style; line, scatter, bar, pie, histogram, box, violin, errorbar, annotate, ablines; `subplot_mosaic`, `bar_label`, outside legends, colorbars; **PCA / t-SNE / UMAP** |
| `seaborn/` | `code_seaborn.py` | `relplot`, `lmplot`, `displot`, `catplot`, `jointplot`, `pairplot`, FacetGrid customization, heatmaps, `seaborn.objects`; **PCA / t-SNE / UMAP** |
| `cvxpy/` | `code_cvxpy.py` | least squares, constrained least squares, LASSO (incl. parallel path) |
| `multiprocessing/` | `code_multiprocessing.py` | `Pool.map` / `map_async` / `starmap` / `starmap_async`, `functools.partial`, `imap` + tqdm, `ProcessPoolExecutor` / `ThreadPoolExecutor` (run as a script) |

## Setup

The environment is managed with conda (conda-forge channel), defined in `environment.yml`.

```bash
conda env create -f environment.yml
conda activate python-notes

# after editing environment.yml
conda env update -f environment.yml --prune
```

Main packages: numpy, pandas, polars, pyarrow, scipy, scikit-learn, umap-learn, cvxpy, matplotlib, seaborn, ipython, ipykernel, tqdm.

## Usage

The note files are cell-based scripts (`# %%` markers). Open one in VS Code (or another editor with
Jupyter support), select the `python-notes` kernel, and run it cell by cell from the project root.

- Exception: `multiprocessing/code_multiprocessing.py` must be run as a script
  (`python multiprocessing/code_multiprocessing.py`), since process pools cannot use functions
  defined in an interactive session on macOS.
- File paths in the notes are relative to the project root (e.g. `Matplotlib/fig.pdf`).
- Figures are saved as PDF.
- seaborn example datasets (`sns.load_dataset`) are downloaded on first use, so an internet connection is needed.
- To run a whole note file without opening plot windows:

  ```bash
  MPLBACKEND=Agg python Matplotlib/code_matplotlib.py
  ```

  This overwrites figures that the note saves, such as `Matplotlib/fig.pdf`.
