
# -*- coding: utf-8 -*-
# pandas notes.
# Cell-based script (`# %%`): run cells in the VS Code / Jupyter interactive window
# or IPython, from the project root.
# pandas 3.x:
#   - Copy-on-Write is always on: every indexing result behaves like a copy, so chained
#     assignment (df["A"][0] = 1) never modifies df. Use df.loc[0, "A"] = 1.
#   - Text columns use the dedicated "str" dtype by default instead of object.

# %% Setup
import pandas as pd
import numpy as np
import math

# %% Series
pd.Series(["A", 1, 2]) # mixed types -> object dtype
pd.Series(["A", "B"]) # all strings -> str dtype (pandas >= 3.0)
pd.Series(np.array([1, 2, 3]))

pd.Series(["A", 1, 2]).index
pd.Series(["A", 1, 2]).values
pd.Series(["A", 1, 2]).to_numpy() # preferred over .values

# %% isin
x = pd.Series(np.array([1, 2, 3]))
x.isin(np.array([3, 5]))
x.isin([3, 5])

# %% map
list(map(lambda x: x**2, [1, 2, 3, 4, 5]))
[v**2 for v in [1, 2, 3, 4, 5]] # list comprehension: more idiomatic
x.map(lambda v: v**2) # element-wise on a Series
x.map({1: "one", 2: "two"}) # dict lookup; missing keys -> NaN

# %% DataFrame
df = pd.DataFrame(
    {
        "A": range(3),
        "B": range(4, 7)
    }
)
df.index
df.values
df.columns
df.columns.name

df.val

df.info()
df.describe()

df.shape
df.dtypes

# %% index
df.reset_index(drop=True)
df.reset_index(drop=False)

# %% np.isclose()
math.sqrt(3) ** 2 == 3
np.isclose(math.sqrt(3) ** 2, 3)

# %% filter
df[(df["B"] > 4) & (df["A"] < 2)]
(df.pipe(lambda df: df[df["B"] > 4])
   .pipe(lambda df: df[df["A"] < 2]))

df.iloc[0] # Series
df.iloc[1:2] # DataFrame
df.iloc[1] # Series

(df.pipe(lambda df: df[df["B"] > 4])
   .pipe(lambda df: df[df["A"] < 2])
   .pipe(lambda df: df[["B"]]))

(df.pipe(lambda df: df[df["B"] > 4])
   .pipe(lambda df: df[df["A"] < 2])
   .pipe(lambda df: df.B))

# method chaining with .loc + callables (same result, no pipe needed)
(df.loc[lambda d: d["B"] > 4]
   .loc[lambda d: d["A"] < 2, ["B"]])

df.query("B > 4 & A < 2")
threshold = 4
df.query("B > @threshold") # refer to local variables with @

# %% arrange
df.sort_values(by=["A", "B"], ascending=True) # first is priority
df.sort_values(by=["A", "B"], ascending=[True, False])
df.nlargest(2, "B")

# %% select
df.loc[:, "A":"B"]

df.drop(columns="B")
df.drop(columns=["B"])

df.B
df["B"] # Series
df[["B"]] # DataFrame
df[["A", "B"]] # DataFrame

starwars_data = pd.DataFrame(
    {
    'name': ['Luke Skywalker', 'Darth Vader', 'Leia Organa', 'Han Solo', 'Yoda'],
    'height': [172, 202, 150, 180, 66],
    'mass': [77, 136, 49, 80, 17],
    'hair_color': ['blond', 'none', 'brown', 'brown', 'white'],
    'eye_color': ['blue', 'yellow', 'brown', 'brown', 'brown']
    }
)

starwars_data.columns.str.endswith("color")
starwars_data.loc[:, starwars_data.columns.str.endswith("color")]

starwars_data.loc[:, starwars_data.columns.str.startswith("h")]
starwars_data.loc[:, starwars_data.columns.str.contains("_")]
starwars_data.loc[:, starwars_data.columns.str.contains("^hair")]
starwars_data.filter(regex="^hair") # same, shorter
starwars_data.filter(like="color")

target = ["name", "height", "skin_color"]
starwars_data.loc[:, starwars_data.columns.isin(target)]

starwars_data.select_dtypes("number") # select by dtype
starwars_data.select_dtypes(exclude="number")

# select columns by a condition (np.issubdtype fails on pandas extension dtypes such as "str")
starwars_data.apply(lambda x: pd.api.types.is_numeric_dtype(x) and x.mean() > 100)
starwars_data.loc[:, starwars_data.apply(lambda x: pd.api.types.is_numeric_dtype(x) and x.mean() > 100)]

df.iloc[:, -1] # Series
df.iloc[:, -1].to_frame() # DataFrame

# %% rename
df.rename(columns={"B": "BBB"})
df.rename(columns=lambda x: x.replace("B", "BBB"))
df.add_prefix("col_")

# %% relocate
df

a = ["A", "B", "C", "D"]
target1 = "D"
target2 = "B"
a.remove(target1)
a.insert(a.index(target2), target1)
a

a = ["A", "B", "C", "D"]
target1 = "D"
target2 = "B"
a.remove(target1)
a.insert(a.index(target2) + 1, target1)
a

temp = list(df.columns)
temp.remove("A")
temp.insert(temp.index("B") + 1, "A")
df[temp]

# move one column to the front
df[["B"] + [c for c in df.columns if c != "B"]]

# %% pickle (.pkl), csv
df = pd.DataFrame(
    {
        "A": range(3),
        "B": range(4, 7)
    }
)

# paths are relative to the project root
df.to_pickle("pandas/test.pkl")
df.to_csv("pandas/test.csv", index=False, header=True, na_rep="NaN", encoding="utf-8")

df_pickle = pd.read_pickle("pandas/test.pkl")
df_csv = pd.read_csv("pandas/test.csv", sep=",", header=0, encoding="utf-8")
# header=None, skiprows=1, skiprows=[1, 3]; careful: skiprows=1 or [0] drops the header line
# nrows=5; read only the first 5 rows (excluding the header)
# na_values=["a", "b"]; treat "a" and "b" as NaN
# dtype={"A": str}; set the dtype of specific columns
# usecols=["A"]; read only some columns
# parse_dates=["date"]; parse columns as datetime
# encoding="utf-8"

df_csv2 = pd.read_csv(
    "pandas/test.csv", sep=",", header=0, encoding="utf-8",
    dtype={"A": str},
    converters={"B": int} # converter wins if a column is also in dtype (ParserWarning)
    )
df_csv2.info()
# int, float, bool, str, datetime, category, object, etc.
# np.float64, np.int32, etc.; nullable dtypes: "Int64", "Float64", "boolean", "string"

df_txt = pd.read_table("pandas/test.csv", sep=",", header=0, encoding="utf-8")
# sep=r"\s+"  (whitespace; replaces the deprecated delim_whitespace=True)
# sep="\t"

# %% melt
df = pd.DataFrame(
    {
        "A": ["Class1", "Class2", "Class3"],
        "B": range(3),
        "C": [8, 8, 8]
    }
)
df

pd.melt(
    df,
    id_vars=["A"],
    var_name="Key",
    value_vars=["B"],
    value_name="Value"
)

df_melt = pd.melt(
    df,
    id_vars=["A"],
    var_name="Key",
    value_vars=["B", "C"],
    value_name="Value"
)

# %% pivot
df_melt

df_melt.pivot(
    columns="Key",
    index="A",
    values="Value"
)

pd.pivot(
    df_melt,
    columns="Key",
    index="A",
    values="Value"
)
df

# pivot_table: aggregates duplicates (pivot raises an error on duplicate index/column pairs)
df_melt.pivot_table(index="A", columns="Key", values="Value", aggfunc="sum")

# %% crosstab, count
cate1 = pd.Categorical(["A", "B", np.nan], categories=["A", "B", "C"])
cate2 = pd.Categorical(["Class1", "Class3", np.nan], categories=["Class1", "Class2", "Class3"])

cate1.categories
cate1.dtype
cate1.reorder_categories(["A", "B", "C"])

pd.crosstab(cate1, cate2)
pd.crosstab(cate1, cate2, dropna=False)

cate1.value_counts(dropna=False)

# %% merge
df1 = pd.DataFrame({"A": ["A", "B"], "B": [1, 2]})
df2 = pd.DataFrame({"A": ["B", "C"], "C": [3, 4]})

df1.merge(df2, how="left", on=["A"])
pd.merge(df1, df2, how="left", on=["A"])
df1.merge(df2, how="outer", on="A", indicator=True) # _merge column: left_only / right_only / both

# %% concat
df1
df2

pd.concat([df1, df2], axis=0)
pd.concat([df1, df2], axis=0, ignore_index=True)
pd.concat([df1, df2], axis=1)

# %% dummy
pd.Series(list("abcabc"))
pd.get_dummies(pd.Series(list("abcabc")), dtype=float)
pd.get_dummies(pd.Series(list("abcabc")), dtype=float, drop_first=True)

# %% unique
pd.unique(pd.Series([2, 1, 3, 3]))
df1["B"].unique()
df1["B"].drop_duplicates()
df1["B"].nunique()

# %% NaN, None
pd.isna(["A", "NaN", pd.NA, np.nan, None])

pd.notna(["A", "NaN", pd.NA, np.nan, None])
~pd.isna(["A", "NaN", pd.NA, np.nan, None])

True and True
True & True
# ~True # Be careful: -2, not False (bitwise inversion on int); deprecated since Python 3.12
not True

["A", "NaN", pd.NA, np.nan, None] == None
pd.Series(["A", "NaN", pd.NA, np.nan, None]) == None
pd.isnull(pd.Series(["A", "NaN", pd.NA, np.nan, None]))

pd.Series(["A", "NaN", pd.NA, np.nan, None]).apply(lambda x: x is None)

# %% to numeric
pd.to_numeric(pd.Series(['1.0', '2', -3]))
pd.to_numeric(pd.Series(['1.0', 'a']), errors="coerce") # invalid -> NaN

# %% mutate
df1.eval("B = B * 2")
df1.eval("BB = B * 2")

df1.assign(B=df1['B'] * 2, C=df1['B'] * 2)

pd.eval("BB = df1.B * 2", target=df1)
df1.assign(BB=df1["B"] ** 2)
df1.assign(BB=lambda d: d["B"] ** 2, BBB=lambda d: d["BB"] + 1) # callables can use columns created earlier

df1.assign(flag=np.where(df1["B"] > 1, "high", "low")) # if-else
df1.assign(bin=pd.cut(df1["B"], bins=[0, 1, 2], labels=["low", "high"])) # binning


# %% NaN
df = pd.DataFrame({
    "x": [1, 2, None, 4, 5],
    "y": [None, 6, 7, None, 9]
})
df

df.dropna()
df.dropna(subset=["x", "y"])
df.dropna(subset=["y"])

df.isna().sum() # NaN count per column
df.fillna({"x": 0, "y": df["y"].mean()})

# %% summarise
df = pd.DataFrame(
    {
        "A": pd.Categorical(["Class1", "Class1", "Class2", "Class2"], categories=["Class1", "Class2"]),
        "B": range(4),
        "C": [7, 7, 10, 10]
    }
)
df

for key, i in df.groupby("A"):
    print(key)
    print(i)


for key, i in df.groupby(["A", "B"]):
    print(key)
    print(i)

df.groupby("A").agg({"B": ["sum", "mean"], "C": "max"})

# named aggregation: flat, readable column names
df.groupby("A").agg(B_sum=("B", "sum"), B_mean=("B", "mean"), C_max=("C", "max"))
df.groupby("A", as_index=False).agg(B_sum=("B", "sum")) # group keys as a column

# transform: group statistic broadcast back to the original rows (dplyr: group_by + mutate)
df.assign(B_group_mean=df.groupby("A")["B"].transform("mean"))

df.groupby("A")["B"].apply(lambda x: x.mean())

# apply: the grouping column is not passed to the function (pandas >= 3.0)
df.groupby("A").apply(lambda x: x["B"].mean() - x["C"].max()) # Series
df.groupby("A").apply(lambda x: (x["B"].mean() - x["C"].max(), x["C"].min())) # Series
df.groupby("A").apply(lambda x: [x["B"].mean() - x["C"].max(), x["C"].min()]) # Series
df.groupby("A").apply(lambda x: {x["B"].mean() - x["C"].max(), x["C"].min()}) # Series

df.groupby("A").apply(lambda x: (x["B"].mean() - x["C"].max(), x["C"].min())).reset_index() # DataFrame

data = df.groupby("A").apply(lambda x: (x["B"].mean() - x["C"].max(), x["C"].min())).reset_index()

result = data.apply(lambda x: pd.Series(x[0]), axis=1)
result.columns = ["New1", "New2"]

result = pd.concat([data["A"], result], axis=1)
result

# simpler: return a Series from apply -> its index becomes the columns
(df.groupby("A")
   .apply(lambda x: pd.Series({"New1": x["B"].mean() - x["C"].max(), "New2": x["C"].min()}))
   .reset_index())
