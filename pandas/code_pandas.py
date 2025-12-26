
# Scikit-learn: 기계 학습을 위한 강력한 머신러닝 라이브러리입니다. Scikit-learn은 분류, 회귀, 군집화, 차원 축소 등 다양한 알고리즘과 데이터 전처리 기능을 제공합니다. 또한 교차 검증, 모델 선택, 파라미터 튜닝 등을 지원하여 모델 개발을 용이하게 합니다.
# Statsmodels: 통계 분석을 위한 패키지로, 회귀 분석, 시계열 분석, 비모수적 테스트 등 다양한 통계적 모델링과 추정 기능을 제공합니다.
# Matplotlib: 데이터 시각화를 위한 가장 대표적인 패키지입니다. 선 그래프, 막대 그래프, 산점도, 히스토그램 등 다양한 종류의 그래프를 그릴 수 있으며, 많은 사용자 정의 옵션도 제공됩니다.
# Seaborn: Matplotlib를 기반으로 한 고급 데이터 시각화 패키지입니다. Seaborn은 통계적 그래픽스 기능을 갖추고 있어 데이터의 분포, 관계, 카테고리 등을 시각화하는 데 특화되어 있습니다.

# -*- coding: utf-8 -*-

import pandas as pd
import numpy as np
import math

# Series
pd.Series(["A", 1, 2])
pd.Series(np.array([1, 2, 3]))

pd.Series(["A", 1, 2]).index
pd.Series(["A", 1, 2]).values

# isin
x = pd.Series(np.array([1, 2, 3]))
x.isin(np.array([3, 5]))
x.isin([3, 5])

# map
list(map(lambda x: x**2, [1, 2, 3, 4, 5]))

# DataFrame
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

df.info()
df.describe()

df.shape

# index
df.reset_index(drop=True)
df.reset_index(drop=False)

# np.isclose()
math.sqrt(3) ** 2 == 3
np.isclose(math.sqrt(3) ** 2, 3)

# filter
df[(df["B"] > 4) & (df["A"] < 2)]
(df.pipe(lambda df: df[df["B"] > 4]) \
.pipe(lambda df: df[df["A"] < 2]))

df.iloc[0] # Series
df.iloc[1:2] # DataFrame
df.iloc[1] # Series

(df.pipe(lambda df: df[df["B"] > 4]) \
.pipe(lambda df: df[df["A"] < 2]) \
.pipe(lambda df: df[["B"]]))

(df.pipe(lambda df: df[df["B"] > 4]) \
.pipe(lambda df: df[df["A"] < 2]) \
.pipe(lambda df: df.B))

df.query("B > 4 & A < 2")

# arrange
df.sort_values(by=["A", "B"], ascending=True) # first is priority

# select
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

target = ["name", "height", "skin_color"]
starwars_data.loc[:, starwars_data.columns.isin(target)]

starwars_data.apply(lambda x: np.issubdtype(x.dtype, np.number) and np.mean(x.dropna()) > 100)
starwars_data.loc[:, starwars_data.apply(lambda x: np.issubdtype(x.dtype, np.number) and np.mean(x.dropna()) > 100)]

df.iloc[:, -1] # Series
df.iloc[:, -1].to_frame() # DataFrame

# rename
df.rename(columns={"B": "BBB"})
df.rename(columns=lambda x: x.replace("B", "BBB"))

# relocate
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

# pickle (.pkl), csv
df = pd.DataFrame(
    {
        "A": range(3),
        "B": range(4, 7)
    }
)

pd.to_pickle(df, "./test.pkl")
df.to_csv("./test.csv", index=False, header=True, na_rep="NaN", encoding="utf-8")

df_pickle = pd.read_pickle("./test.pkl")
df_csv = pd.read_csv("./test.csv", sep=",", header=0, encoding="utf-8")
# header=None, skiprows=1, skiprows=[1, 3]; 1, [0] 이면 header 날아가니 조심
# nrows=5; 헤더 빼고 5줄만 읽고 싶을 때
# na_values=["a", "b"]; a, b 를 NaN 으로 처리
# dtype={"A": str}; 특정 컬럼의 데이터형을 지정해줌
# encoding="utf-8"

df_csv2 = pd.read_csv(
    "./test.csv", sep=",", header=0, encoding="utf-8",
    dtype=str,
    converters={"B": int}
    )
df_csv2.info()
# int, float, bool, str, datetime, category, object 등
# np.float64, np.int32 등

df_txt = pd.read_table("./test.csv", sep=",", header=0, encoding="utf-8")
# sep="\s+"
# sep="\t"

# melt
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

# pivot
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

# crosstab, count
cate1 = pd.Categorical(["A", "B", np.nan], categories=["A", "B", "C"])
cate2 = pd.Categorical(["Class1", "Class3", np.nan], categories=["Class1", "Class2", "Class3"])

cate1.categories
cate1.dtype
cate1.reorder_categories(["A", "B", "C"])

pd.crosstab(cate1, cate2)
pd.crosstab(cate1, cate2, dropna=False)

cate1.value_counts(dropna=False)

# merge
df1 = pd.DataFrame({"A": ["A", "B"], "B": [1, 2]})
df2 = pd.DataFrame({"A": ["B", "C"], "C": [3, 4]})

df1.merge(df2, how="left", on=["A"])
pd.merge(df1, df2, how="left", on=["A"])

# concat
df1
df2

pd.concat([df1, df2], axis=0)
pd.concat([df1, df2], axis=1)

# dummy
pd.Series(list("abcabc"))
pd.get_dummies(pd.Series(list("abcabc")), dtype=float)
pd.get_dummies(pd.Series(list("abcabc")), dtype=float, drop_first=True)

# unique
pd.unique(pd.Series([2, 1, 3, 3]))
df1["B"].unique()
df1["B"].drop_duplicates()

# NaN, None
pd.isna(["A", "NaN", pd.NA, np.nan, None])

pd.notna(["A", "NaN", pd.NA, np.nan, None])
~pd.isna(["A", "NaN", pd.NA, np.nan, None])

True and True
True & True
~True # Be careful
not True

["A", "NaN", pd.NA, np.nan, None] == None
pd.Series(["A", "NaN", pd.NA, np.nan, None]) == None
pd.isnull(pd.Series(["A", "NaN", pd.NA, np.nan, None]))

pd.Series(["A", "NaN", pd.NA, np.nan, None]).apply(lambda x: x is None)

# to numeric
pd.to_numeric(pd.Series(['1.0', '2', -3]))

# mutate
df1.eval("B = B * 2")
df1.eval("BB = B * 2")

df1.assign(B=df1['B'] * 2, C=df1['B'] * 2)

pd.eval("BB = df1.B * 2", target=df1)
df1.assign(BB=df1["B"] ** 2)


# NaN
df = pd.DataFrame({
    "x": [1, 2, None, 4, 5],
    "y": [None, 6, 7, None, 9]
})
df

df.dropna()
df.dropna(subset=["x", "y"])
df.dropna(subset=["y"])

# summarise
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

df.groupby("A")["B"].apply(lambda x: x.mean())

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