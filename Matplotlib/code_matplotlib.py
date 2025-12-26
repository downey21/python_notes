
# -*- coding: utf-8 -*-

import matplotlib as mpl
mpl.use("Qt5Agg")
import matplotlib.pyplot as plt
%matplotlib qt
plt.style.use(["seaborn-paper"])
import numpy as np
from numpy.random import default_rng
import pandas as pd


# OO (object-oriented) style

# line, scatter, bar plot
fig = plt.figure(figsize=(5, 15), dpi=300, constrained_layout=True) # fig.tight_layout()

ax1 = fig.add_subplot(4, 1, 1)
x = np.linspace(0, 2, 20)
ax1.plot(
    x,
    x,
    marker="",
    markersize=1,
    color = "blue",
    linewidth=2,
    linestyle="solid", # solid, dashed, dashdot, dotted
    alpha = 0.5,
    label="linear"
)
ax1.scatter(x, x**2, s=1, c="green", marker="s", label="quadratic")
ax1.set(
    xlim=(0, 3), xticks=np.arange(1, 3, 0.2)
)
ax1.set_xlabel("x label")
ax1.set_ylabel("y label")
ax1.set_title("Simple Plot")
ax1.legend(title="title", loc="best") # best, upper right, upper left, lower left, lower right

ax2 = fig.add_subplot(4, 1, 2)
x = pd.Categorical(["A", "B", "C", "D", "E"])
y = np.linspace(0, 2, 5)
ax2.bar(x, y, width=0.5, edgecolor="black", linewidth=1, color="green")

# pie plot
ax3 = fig.add_subplot(4, 1, 3)
x = [2, 2, 4, 4]
ax3.pie(
    x,
    radius=3,
    center=(4, 4),
    wedgeprops={"linewidth": 1, "edgecolor": "white"},
    frame=True
)

ax4 = fig.add_subplot(4, 1, 4)
x = [2, 2, 4, 4]
colors = plt.get_cmap('Blues')(np.linspace(0.2, 0.7, len(x)))
ax4.pie(
    x,
    colors=colors,
    radius=3,
    center=(4, 4),
    wedgeprops={"linewidth": 1, "edgecolor": "white"},
    frame=True
)

# fig.show()
fig.savefig("./fig.pdf", dpi=300, format="pdf")


# histogram
x = np.linspace(0, 2, 10)
fig, ax = plt.subplots(figsize=(5, 2.7), layout="constrained")
ax.hist(
    x,
    bins=8,
    rwidth=1,
    color="red",
    edgecolor="black",
    linewidth=1
)
ax.set(
    xlim=(0, 3), xticks=np.arange(1, 3, 0.2)
)
ax.set_aspect(aspect=0.2)
ax.set_box_aspect(aspect=3)

# line
rng = default_rng(123)
x = np.linspace(0, 8, 16)
y1 = 3 + 4*x/8 + rng.uniform(0.0, 0.5, len(x))
y2 = 1 + 2*x/8 + rng.uniform(0.0, 0.5, len(x))

fig, ax = plt.subplots()
ax.fill_between(x, y1, y2, alpha=0.5, linewidth=0)
ax.plot(x, (y1 + y2)/2, linewidth=2)

# box plot
rng = default_rng(123)
D = rng.normal((3, 5, 4), (1.25, 1.00, 1.25), (100, 3))
fig, ax = plt.subplots()
ax.boxplot(
    D,
    positions=[2, 4, 10],
    widths=1.5,
    patch_artist=True,
    showmeans=True,
    showfliers=True,
    medianprops={"color": "white", "linewidth": 0.5},
    boxprops={"facecolor": "blue", "edgecolor": "black", "linewidth": 0.5},
    whiskerprops={"color": "red", "linewidth": 1.5},
    capprops={"color": "green", "linewidth": 0},
    flierprops={"marker": "o", "markeredgecolor": "red", "markerfacecolor": "red", "markersize": 4}
)

# violin plot
rng = default_rng(123)
D = rng.normal((3, 5, 4), (1.25, 1.00, 1.25), (100, 3))
fig, ax = plt.subplots()
violin = ax.violinplot(
    D,
    positions=[2, 4, 10],
    widths=1.5,
    showextrema=False
)
for pc in violin["bodies"]:
    pc.set_facecolor("white")
    pc.set_edgecolor("black")
    pc.set_alpha(1)
    pc.set_linewidth(1)

# errorbar
x = [2, 4, 6]
y = [3.6, 5, 4.2]
yerr = [0.9, 1.2, 0.5]
fig, ax = plt.subplots()
ax.errorbar(x, y, yerr, fmt='o', linewidth=2, capsize=6, ecolor="red", color="blue")

# jitter plot
rng = default_rng(123)
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
jittered_x = [point + rng.uniform(-0.5, 0.5) for point in x]
jittered_y = [point + rng.uniform(-0.5, 0.5) for point in y]
fig, ax = plt.subplots()
ax.scatter(jittered_x, jittered_y, marker='o')

# annotate
x = [1, 1, 2, 2, 1.5]
y = [1, 2, 1, 2, 1.5]
text = ["bottom-left", "bottom-right", "top-left", "top-right", "center"]
fig, ax = plt.subplots(figsize=(8, 6))
ax.scatter(x, y, color="red")
for i, txt in enumerate(text):
    ax.annotate(txt, (x[i], y[i]), textcoords="offset points", xytext=(0,10), ha='center', va='bottom')
ax.annotate("Some text", (3, 1.5), textcoords="offset points", xytext=(0,10), ha='right', va='bottom')
ax.set(
    xlim=(0, 4), xticks=np.arange(1, 3, 0.2),
    ylim=(0, 3)
)

# abline
x = np.linspace(0, 2, 20)
fig, ax = plt.subplots(figsize=(8, 6))
ax.scatter(x, x**2, s=1, c="green", label="quadratic")
ax.axhline(y=1, color='gray', linestyle='--', linewidth=0.5)
ax.axvline(x=1, color='gray', linestyle='--', linewidth=0.5)
ax.axline(xy1=(0, 2), slope=0.2, color='red', linestyle='--', linewidth=0.5)


# pyplot style
x = np.linspace(0, 2, 100)
plt.figure(figsize=(5, 2.7), layout="constrained")
plt.plot(x, x, label="linear")
plt.plot(x, x**2, label="quadratic")
plt.plot(x, x**3, label="cubic")
plt.xlabel("x label")
plt.ylabel("y label")
plt.title("Simple Plot")
plt.legend()

# multiple
names = ['group_a', 'group_b', 'group_c']
values = [1, 10, 100]

plt.figure(figsize=(9, 3))

plt.subplot(131)
plt.bar(names, values)
plt.subplot(132)
plt.scatter(names, values)
plt.subplot(133)
plt.plot(names, values)
plt.suptitle('Categorical Plotting')











###

import matplotlib.pyplot as plt
import seaborn as sns

# 데이터 가져오기 (예시 데이터로 seaborn의 mpg 데이터 활용)
df = sns.load_dataset('mpg')

# 그래프 그리기
plt.figure(figsize=(8, 6))
sns.boxplot(data=df, x='class', y='hwy', hue='drv')

# 그래프 축과 제목 설정
plt.xlabel('Class')
plt.ylabel('Highway MPG')
plt.title('Boxplot of Highway MPG by Class with Drivetrain')

# 범례 위치 설정
plt.legend(title='Drivetrain', loc='best')

# 그래프 보여주기
plt.show()



###


import matplotlib.pyplot as plt
import seaborn as sns

# 데이터 가져오기 (예시 데이터로 seaborn의 diamonds 데이터 활용)
df = sns.load_dataset('diamonds')

# 그래프 그리기
plt.figure(figsize=(8, 6))
sns.kdeplot(data=df, x='carat', fill=True)

# 그래프 축과 제목 설정
plt.xlabel('Carat')
plt.ylabel('Density')
plt.title('Density Plot of Carat')

# 그래프 보여주기
plt.show()

##

import matplotlib.pyplot as plt
import seaborn as sns

# 데이터 가져오기 (예시 데이터로 seaborn의 mtcars 데이터 활용)
df = sns.load_dataset('mtcars')

# 그래프 그리기
plt.figure(figsize=(8, 6))
plt.scatter(df['wt'], df['mpg'])

# 회귀선 그리기
sns.regplot(x='wt', y='mpg', data=df, ci=None, line_kws={'color':'red'})

# 그래프 축과 제목 설정
plt.xlabel('Weight')
plt.ylabel('Miles per Gallon')
plt.title('Scatter Plot of Weight vs MPG with Regression Line')

# 그래프 보여주기
plt.show()


##
import matplotlib.pyplot as plt
import seaborn as sns

# 데이터 가져오기 (예시 데이터로 seaborn의 mtcars 데이터 활용)
df = sns.load_dataset('mtcars')

# 그래프 그리기
plt.figure(figsize=(8, 6))
plt.scatter(df['wt'], df['mpg'])

# 회귀선 그리기
sns.regplot(x='wt', y='mpg', data=df)

# 그래프 축과 제목 설정
plt.xlabel('Weight')
plt.ylabel('Miles per Gallon')
plt.title('Scatter Plot of Weight vs MPG with Regression Line')

# 그래프 보여주기
plt.show()

## 

import seaborn as sns

# 데이터 가져오기 (예시 데이터로 seaborn의 mtcars 데이터 활용)
df = sns.load_dataset('mtcars')

# 그래프 그리기
sns.scatterplot(x='wt', y='mpg', data=df)
sns.rugplot(x='wt', data=df, height=0.1, color='gray', alpha=0.5)

# 그래프 축과 제목 설정
plt.xlabel('Weight')
plt.ylabel('Miles per Gallon')
plt.title('Scatter Plot of Weight vs MPG with Rug Plot')

# 그래프 보여주기
plt.show()


##


# %%
import matplotlib 
matplotlib.use("Agg") # Svg, Pdf
import matplotlib.pyplot as plt
%matplotlib inline

x = [1, 2, 3, 4, 5]
y = [1, 4, 9, 16, 25]

plt.plot(x, y)
plt.show()
# %%