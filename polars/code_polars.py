
# -*- coding: utf-8 -*-
# polars notes.
# Cell-based script (`# %%`): run cells in the VS Code / Jupyter interactive window
# or IPython, from the project root.
# Sections follow pandas/code_pandas.py, so the two notes can be compared side by side.
#
# Key differences from pandas:
#   - No index: rows are addressed by position; use columns for keys.
#   - Expressions (pl.col(...)) inside contexts: select / with_columns / filter / group_by().agg.
#     Expressions in one context run in parallel.
#   - Missing values are null (None). NaN is a valid float value, separate from null.
#   - Lazy API (df.lazy() / pl.scan_*) builds a query plan that is optimized before running.

# %% Setup
from datetime import date

import numpy as np
import pandas as pd
import polars as pl
import polars.selectors as cs # column selectors: cs.numeric(), cs.ends_with(...), ...

# pl.Config.set_tbl_rows(20) # display options (rows / columns / string length)

# %% Series
pl.Series("x", [1, 2, 3])
pl.Series([1, 2, 3], dtype=pl.Float64)
pl.Series(["A", "B", None]) # None -> null

x = pl.Series("x", [1, 2, 3])
x.dtype
x.to_list()
x.to_numpy()

# %% is_in
x.is_in([3, 5])

# %% map (prefer native expressions; Python functions are slow and not parallel)
x ** 2
x.map_elements(lambda v: v ** 2, return_dtype=pl.Int64) # only when no native expression exists (emits PolarsInefficientMapWarning here)
x.replace_strict({1: "one", 2: "two"}, default=None) # dict lookup

# %% DataFrame
df = pl.DataFrame(
    {
        "A": range(3),
        "B": range(4, 7)
    }
)
df
df.columns
df.dtypes
df.schema # column name -> dtype
df.shape
df.height, df.width

df.describe()
df.glimpse() # compact transposed overview
df.head(2)

# %% indexing (no index; positional access only)
df[0] # first row as a DataFrame
df.row(0) # first row as a tuple
df.row(0, named=True) # as a dict
df[0, "A"] # single value
df.item(0, "A")
df["A"] # Series
df.slice(1, 1) # offset, length
df.with_row_index() # add an explicit row number column ("index")

# %% filter
df.filter((pl.col("B") > 4) & (pl.col("A") < 2))
df.filter(pl.col("B") > 4, pl.col("A") < 2) # several predicates are combined with AND

df.filter(pl.col("B") > 4).select("B") # DataFrame
df.filter(pl.col("B") > 4).get_column("B") # Series

threshold = 4
df.filter(pl.col("B") > threshold) # plain Python variables, no @ needed
df.filter(pl.col("A").is_between(0, 1)) # inclusive by default
df.sql("SELECT * FROM self WHERE B > 4 AND A < 2") # SQL on a DataFrame

# %% arrange
df.sort(["A", "B"]) # first is priority
df.sort(["A", "B"], descending=[False, True])
df.top_k(2, by="B")

# %% select
df.select("A", "B")
df.select(pl.col("A"), pl.col("B") * 2) # expressions
df.select(pl.all().exclude("B"))
df.drop("B")

starwars_data = pl.DataFrame(
    {
    'name': ['Luke Skywalker', 'Darth Vader', 'Leia Organa', 'Han Solo', 'Yoda'],
    'height': [172, 202, 150, 180, 66],
    'mass': [77, 136, 49, 80, 17],
    'hair_color': ['blond', 'none', 'brown', 'brown', 'white'],
    'eye_color': ['blue', 'yellow', 'brown', 'brown', 'brown']
    }
)

starwars_data.select(cs.ends_with("color"))
starwars_data.select(cs.starts_with("h"))
starwars_data.select(cs.contains("_"))
starwars_data.select(cs.matches("^hair")) # regex
starwars_data.select(cs.numeric())
starwars_data.select(cs.string())
starwars_data.select(cs.numeric() | cs.by_name("name")) # selectors combine with | & - ~
starwars_data.select(pl.col("^.*color$")) # pl.col also accepts a regex wrapped in ^...$

target = ["name", "height", "skin_color"]
starwars_data.select(cs.by_name(target, require_all=False)) # ignore names that do not exist

# select columns by a condition: numeric columns whose mean > 100
starwars_data.select(
    [s.name for s in starwars_data.select(cs.numeric()) if s.mean() > 100]
)

# %% rename
df.rename({"B": "BBB"})
df.rename(lambda c: c.replace("B", "BBB"))
df.select(pl.all().name.prefix("col_"))

# %% relocate
df.select("B", pl.all().exclude("B")) # move B to the front
df.select(pl.all().exclude("A"), "A") # move A to the end

# %% mutate: with_columns
df.with_columns(pl.col("B") * 2) # overwrite B
df.with_columns((pl.col("B") * 2).alias("BB")) # new column
df.with_columns(BB=pl.col("B") * 2, C=pl.lit(1)) # keyword form; pl.lit for constants

# expressions in one with_columns run in parallel and cannot see each other's results;
# chain with_columns calls to use a column created earlier
df.with_columns(BB=pl.col("B") ** 2).with_columns(BBB=pl.col("BB") + 1)

# if-else
df.with_columns(
    flag=pl.when(pl.col("B") > 4).then(pl.lit("high")).otherwise(pl.lit("low"))
)
df.with_columns(
    level=pl.when(pl.col("B") < 5).then(pl.lit("low"))
            .when(pl.col("B") < 6).then(pl.lit("mid"))
            .otherwise(pl.lit("high"))
)

# binning
df.with_columns(bin=pl.col("B").bin_intervals([5, 6], labels=["low", "mid", "high"])) # polars 2.x (replaces cut); [left, right) bins by default; experimental

# %% csv, parquet (paths are relative to the project root)
df = pl.DataFrame(
    {
        "A": range(3),
        "B": range(4, 7)
    }
)

df.write_csv("polars/test.csv")
df.write_parquet("polars/test.parquet") # columnar, typed, compressed: preferred over csv / pickle

df_csv = pl.read_csv("polars/test.csv")
df_parquet = pl.read_parquet("polars/test.parquet")
# separator=","; has_header=True; skip_rows=1; n_rows=5
# null_values=["a", "b"]; treat "a" and "b" as null
# schema_overrides={"A": pl.String}; set the dtype of specific columns
# columns=["A"]; read only some columns
# try_parse_dates=True; parse date-like columns
# infer_schema_length=10000; rows used to infer dtypes (None = all rows)

df_csv2 = pl.read_csv("polars/test.csv", schema_overrides={"A": pl.String})
df_csv2.schema

# %% lazy API
lf = pl.scan_csv("polars/test.csv") # nothing is read yet
query = (
    lf
    .filter(pl.col("B") > 4)
    .with_columns(BB=pl.col("B") * 2)
    .select("A", "BB")
)
print(query.explain()) # optimized plan: filter / column selection pushed down to the reader
query.collect() # run -> DataFrame

df.lazy().group_by("A").agg(pl.col("B").sum()).collect() # eager DataFrame -> lazy -> collect

# %% unpivot (pandas: melt)
df = pl.DataFrame(
    {
        "A": ["Class1", "Class2", "Class3"],
        "B": range(3),
        "C": [8, 8, 8]
    }
)
df

df.unpivot(index="A", on="B", variable_name="Key", value_name="Value")

df_long = df.unpivot(index="A", on=["B", "C"], variable_name="Key", value_name="Value")
df_long

# %% pivot
df_long.pivot(on="Key", index="A", values="Value")
df_long.pivot(on="Key", index="A", values="Value", aggregate_function="sum") # aggregate duplicates

# %% categorical, count (crosstab)
pl.Series(["A", "B", None], dtype=pl.Categorical) # categories inferred from the data
cate1 = pl.Series("cate1", ["A", "B", None], dtype=pl.Enum(["A", "B", "C"])) # fixed categories and order
cate2 = pl.Series("cate2", ["Class1", "Class3", None], dtype=pl.Enum(["Class1", "Class2", "Class3"]))
cate1.dtype.categories # Enum categories (cat.get_categories() was removed in polars 2.0)
cate1.unique() # values actually present

cate1.value_counts()

counts = pl.DataFrame([cate1, cate2])
counts.group_by("cate1", "cate2").len() # long-format counts
(counts.group_by("cate1", "cate2").len()
       .sort("cate1", "cate2") # group_by order is not deterministic; Enum sorts by category order
       .pivot(on="cate2", index="cate1", values="len")
       .fill_null(0)) # crosstab; nulls are kept as their own row / column

# %% join (pandas: merge)
df1 = pl.DataFrame({"A": ["A", "B"], "B": [1, 2]})
df2 = pl.DataFrame({"A": ["B", "C"], "C": [3, 4]})

df1.join(df2, on="A", how="left") # inner (default), left, right, full, semi, anti, cross
df1.join(df2, on="A", how="full", coalesce=True) # coalesce=True: one key column
df1.join(df2, on="A", how="anti") # rows of df1 without a match in df2

# %% concat
pl.concat([df1, df1], how="vertical") # same columns
pl.concat([df1, df2], how="diagonal") # union of columns, missing -> null
pl.concat([df1, df2.rename({"A": "A2"})], how="horizontal") # column names must be unique

# %% dummy
pl.DataFrame({"x": list("abcabc")}).to_dummies()
pl.DataFrame({"x": list("abcabc")}).to_dummies(drop_first=True)

# %% unique
pl.Series([2, 1, 3, 3]).unique() # not order-preserving
pl.Series([2, 1, 3, 3]).unique(maintain_order=True)
df1["B"].n_unique()
df1.unique(subset=["A"], keep="first")

# %% null, NaN
s = pl.Series([1.0, None, np.nan])
s.is_null() # only None
s.is_nan() # only NaN (null stays null)
s.fill_nan(None).is_null() # treat NaN as missing

pl.Series(["A", "NaN", None]).is_null() # the string "NaN" is just a string

# %% cast (pandas: to_numeric)
pl.Series(["1.0", "2", "-3"]).cast(pl.Float64)
pl.Series(["1.0", "a"]).cast(pl.Float64, strict=False) # invalid -> null
df1.with_columns(pl.col("B").cast(pl.Float64))

# %% null handling
df = pl.DataFrame({
    "x": [1, 2, None, 4, 5],
    "y": [None, 6, 7, None, 9]
})
df

df.drop_nulls()
df.drop_nulls(subset=["y"])
df.null_count() # null count per column

df.fill_null(0)
df.with_columns(pl.col("y").fill_null(pl.col("y").mean()))
df.with_columns(pl.col("y").fill_null(strategy="forward"))

# %% strings, dates
starwars_data.with_columns(
    upper=pl.col("name").str.to_uppercase(),
    first=pl.col("name").str.split(" ").list.first(),
    has_sky=pl.col("name").str.contains("Sky"),
)

dates = pl.DataFrame({"d": pl.date_range(date(2024, 1, 30), date(2024, 2, 2), "1d", eager=True)})
dates.with_columns(
    year=pl.col("d").dt.year(),
    month=pl.col("d").dt.month(),
    weekday=pl.col("d").dt.weekday(), # Monday = 1
    next_week=pl.col("d").dt.offset_by("1w"),
)
pl.Series(["2024-01-30"]).str.to_date("%Y-%m-%d")

# %% summarise: group_by + agg
df = pl.DataFrame(
    {
        "A": pl.Series(["Class1", "Class1", "Class2", "Class2"], dtype=pl.Enum(["Class1", "Class2"])),
        "B": range(4),
        "C": [7, 7, 10, 10]
    }
)
df

for key, sub in df.group_by("A", maintain_order=True): # key is a tuple
    print(key)
    print(sub)

df.group_by("A", maintain_order=True).agg( # group order is not guaranteed without maintain_order
    pl.col("B").sum().alias("B_sum"),
    pl.col("B").mean().alias("B_mean"),
    pl.col("C").max().alias("C_max"),
    pl.len().alias("n"),
)

# arbitrary expressions per group (pandas: groupby().apply with a lambda)
df.group_by("A", maintain_order=True).agg(
    New1=pl.col("B").mean() - pl.col("C").max(),
    New2=pl.col("C").min(),
)

df.group_by("A").agg(pl.col("B")) # list column of the group's values

# window function: group statistic broadcast back to the rows (pandas: transform)
df.with_columns(B_group_mean=pl.col("B").mean().over("A"))
df.with_columns(B_rank=pl.col("B").rank().over("A"))

# %% pandas / NumPy interop
pdf = df.to_pandas() # polars -> pandas
pl.from_pandas(pdf) # pandas -> polars
df.select(cs.numeric()).to_numpy() # 2D array
