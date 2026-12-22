
# -*- coding: utf-8 -*-
# Matplotlib notes.
# Cell-based script (`# %%`): run cells in the VS Code / Jupyter interactive window
# or IPython, from the project root.

# %% Setup
import matplotlib as mpl
import matplotlib.pyplot as plt
# Backend selection
#   In IPython / Jupyter, use a magic instead of mpl.use(...):
#     %matplotlib inline   -> static images in the notebook / interactive window
#     %matplotlib qt       -> separate interactive windows (requires pyqt)
#     %matplotlib widget   -> interactive figures inside notebooks (requires ipympl)
#   In plain Python scripts: mpl.use("QtAgg") for windows, mpl.use("Agg") for file output only.
#   ("Qt5Agg" is the old Qt5-only name; "QtAgg" works with any Qt binding.)
plt.style.use("seaborn-v0_8-paper")  # "seaborn-paper" was renamed in Matplotlib 3.6 and removed in 3.8
import numpy as np
from numpy.random import default_rng
import pandas as pd


# OO (object-oriented) style

# %% line, scatter, bar plot
fig = plt.figure(figsize=(5, 15), dpi=300, layout="constrained") # fig.tight_layout()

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
colors = mpl.colormaps["Blues"](np.linspace(0.2, 0.7, len(x))) # colormap registry (replaces cm.get_cmap)
ax4.pie(
    x,
    colors=colors,
    radius=3,
    center=(4, 4),
    wedgeprops={"linewidth": 1, "edgecolor": "white"},
    frame=True
)

# fig.show()
fig.savefig("Matplotlib/fig.pdf", format="pdf") # path relative to the project root


# %% histogram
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

# %% line
rng = default_rng(123)
x = np.linspace(0, 8, 16)
y1 = 3 + 4*x/8 + rng.uniform(0.0, 0.5, len(x))
y2 = 1 + 2*x/8 + rng.uniform(0.0, 0.5, len(x))

fig, ax = plt.subplots()
ax.fill_between(x, y1, y2, alpha=0.5, linewidth=0)
ax.plot(x, (y1 + y2)/2, linewidth=2)

# %% box plot
rng = default_rng(123)
D = rng.normal((3, 5, 4), (1.25, 1.00, 1.25), (100, 3))
fig, ax = plt.subplots()
ax.boxplot(
    D,
    positions=[2, 4, 10],
    widths=1.5,
    tick_labels=["a", "b", "c"], # Matplotlib >= 3.9 (formerly `labels`)
    orientation="vertical", # Matplotlib >= 3.10 (formerly `vert=True`)
    patch_artist=True,
    showmeans=True,
    showfliers=True,
    medianprops={"color": "white", "linewidth": 0.5},
    boxprops={"facecolor": "blue", "edgecolor": "black", "linewidth": 0.5},
    whiskerprops={"color": "red", "linewidth": 1.5},
    capprops={"color": "green", "linewidth": 0},
    flierprops={"marker": "o", "markeredgecolor": "red", "markerfacecolor": "red", "markersize": 4}
)

# %% violin plot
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

# %% errorbar
x = [2, 4, 6]
y = [3.6, 5, 4.2]
yerr = [0.9, 1.2, 0.5]
fig, ax = plt.subplots()
ax.errorbar(x, y, yerr, fmt='o', linewidth=2, capsize=6, ecolor="red", color="blue")

# %% jitter plot
rng = default_rng(123)
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 6, 8, 10])
jittered_x = x + rng.uniform(-0.5, 0.5, size=x.size) # vectorized instead of a list comprehension
jittered_y = y + rng.uniform(-0.5, 0.5, size=y.size)
fig, ax = plt.subplots()
ax.scatter(jittered_x, jittered_y, marker='o')

# %% annotate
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

# %% abline
x = np.linspace(0, 2, 20)
fig, ax = plt.subplots(figsize=(8, 6))
ax.scatter(x, x**2, s=1, c="green", label="quadratic")
ax.axhline(y=1, color='gray', linestyle='--', linewidth=0.5)
ax.axvline(x=1, color='gray', linestyle='--', linewidth=0.5)
ax.axline(xy1=(0, 2), slope=0.2, color='red', linestyle='--', linewidth=0.5)

# %% subplot_mosaic: named axes from a text layout
fig, axd = plt.subplot_mosaic(
    [["left", "upper right"],
     ["left", "lower right"]],
    figsize=(6, 4), layout="constrained",
)
x = np.linspace(0, 2, 50)
axd["left"].plot(x, x**2)
axd["upper right"].bar(["A", "B", "C"], [3, 7, 5])
axd["lower right"].scatter(x, np.sin(3 * x), s=4)
for name, ax in axd.items():
    ax.set_title(name)

# %% bar_label: value labels on bars
fig, ax = plt.subplots()
bars = ax.bar(["A", "B", "C"], [3.2, 7.1, 5.4], color="tab:blue")
ax.bar_label(bars, fmt="%.1f", padding=2)

# %% legend outside the axes (Matplotlib >= 3.7, needs constrained layout)
x = np.linspace(0, 2, 50)
fig, ax = plt.subplots(figsize=(5, 3), layout="constrained")
ax.plot(x, x, label="linear")
ax.plot(x, x**2, label="quadratic")
fig.legend(loc="outside right upper")

# %% scatter with colormap + colorbar
rng = default_rng(123)
x, y = rng.normal(size=(2, 200))
fig, ax = plt.subplots(layout="constrained")
sc = ax.scatter(x, y, c=np.hypot(x, y), cmap="viridis", s=10)
fig.colorbar(sc, ax=ax, label="distance from origin")


# %% Dimensionality reduction: PCA, t-SNE, UMAP
from sklearn.datasets import load_digits
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
import umap # conda/pip package name: umap-learn

digits = load_digits() # 1797 samples x 64 features (8x8 images), bundled with scikit-learn
X = StandardScaler().fit_transform(digits.data)
y = digits.target

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

# t-SNE: perplexity ~ 5-50; init="pca" is the default since scikit-learn 1.2.
# For high-dimensional data, reducing to ~50 PCs first is common: TSNE().fit_transform(PCA(50).fit_transform(X))
X_tsne = TSNE(n_components=2, perplexity=30, random_state=0).fit_transform(X)

# UMAP: n_neighbors (local vs global structure), min_dist (cluster tightness).
# Setting random_state makes it reproducible but disables parallelism.
# umap-learn >= 0.6 warns about `compatibility_layout`: True keeps the classic 0.5.x results,
# False opts in to the new (Adam-based) layout that will become the default.
X_umap = umap.UMAP(n_components=2, n_neighbors=15, min_dist=0.1, random_state=0).fit_transform(X)

embeddings = {"PCA": X_pca, "t-SNE": X_tsne, "UMAP": X_umap}
fig, axes = plt.subplots(1, 3, figsize=(12, 4), layout="constrained")
for ax, (name, emb) in zip(axes, embeddings.items()):
    sc = ax.scatter(emb[:, 0], emb[:, 1], c=y, cmap="tab10", s=3, alpha=0.8)
    ax.set(title=name, xlabel=f"{name} 1", ylabel=f"{name} 2", xticks=[], yticks=[])
evr = pca.explained_variance_ratio_
axes[0].set(xlabel=f"PC1 ({evr[0]:.1%})", ylabel=f"PC2 ({evr[1]:.1%})")
fig.legend(*sc.legend_elements(), title="digit", loc="outside right center")

# %% PCA: cumulative explained variance (scree plot)
pca_full = PCA().fit(X)
cumvar = np.cumsum(pca_full.explained_variance_ratio_)
n_90 = np.searchsorted(cumvar, 0.9) + 1 # number of PCs needed for 90% variance
fig, ax = plt.subplots(figsize=(5, 3), layout="constrained")
ax.plot(np.arange(1, cumvar.size + 1), cumvar, marker="o", markersize=2)
ax.axhline(0.9, color="gray", linestyle="--", linewidth=0.5)
ax.axvline(n_90, color="gray", linestyle="--", linewidth=0.5)
ax.set(xlabel="Number of components", ylabel="Cumulative explained variance", ylim=(0, 1.02))


# pyplot style

# %% pyplot
x = np.linspace(0, 2, 100)
plt.figure(figsize=(5, 2.7), layout="constrained")
plt.plot(x, x, label="linear")
plt.plot(x, x**2, label="quadratic")
plt.plot(x, x**3, label="cubic")
plt.xlabel("x label")
plt.ylabel("y label")
plt.title("Simple Plot")
plt.legend()

# %% multiple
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


# Matplotlib + seaborn

# %% grouped box plot
import seaborn as sns

# Load data (seaborn's mpg dataset as an example; downloaded on first use)
df = sns.load_dataset('mpg')

# Draw the plot
plt.figure(figsize=(8, 6))
sns.boxplot(data=df, x='cylinders', y='mpg', hue='origin')

# Axis labels and title
plt.xlabel('Cylinders')
plt.ylabel('Miles per Gallon')
plt.title('Boxplot of MPG by Cylinders with Origin')

# Legend position
plt.legend(title='Origin', loc='best')

# Show the plot
plt.show()


# %% density plot
# Load data (seaborn's diamonds dataset as an example)
df = sns.load_dataset('diamonds')

# Draw the plot
plt.figure(figsize=(8, 6))
sns.kdeplot(data=df, x='carat', fill=True)

# Axis labels and title
plt.xlabel('Carat')
plt.ylabel('Density')
plt.title('Density Plot of Carat')

# Show the plot
plt.show()

# %% scatter + regression line (no confidence band)
# Load data (seaborn has no mtcars dataset; the mpg dataset has similar columns)
df = sns.load_dataset('mpg')

# Draw the plot
plt.figure(figsize=(8, 6))
plt.scatter(df['weight'], df['mpg'])

# Regression line (scatter=False: points are already drawn above)
sns.regplot(x='weight', y='mpg', data=df, scatter=False, ci=None, line_kws={'color':'red'})

# Axis labels and title
plt.xlabel('Weight')
plt.ylabel('Miles per Gallon')
plt.title('Scatter Plot of Weight vs MPG with Regression Line')

# Show the plot
plt.show()


# %% scatter + regression line (95% confidence band)
df = sns.load_dataset('mpg')

# Draw the plot (regplot draws the points itself)
plt.figure(figsize=(8, 6))
sns.regplot(x='weight', y='mpg', data=df)

# Axis labels and title
plt.xlabel('Weight')
plt.ylabel('Miles per Gallon')
plt.title('Scatter Plot of Weight vs MPG with Regression Line')

# Show the plot
plt.show()

# %% scatter + rug plot
df = sns.load_dataset('mpg')

# Draw the plot
plt.figure(figsize=(8, 6))
sns.scatterplot(x='weight', y='mpg', data=df)
sns.rugplot(x='weight', data=df, height=0.1, color='gray', alpha=0.5)

# Axis labels and title
plt.xlabel('Weight')
plt.ylabel('Miles per Gallon')
plt.title('Scatter Plot of Weight vs MPG with Rug Plot')

# Show the plot
plt.show()


# %% minimal example
x = [1, 2, 3, 4, 5]
y = [1, 4, 9, 16, 25]

plt.plot(x, y)
plt.show()
# %%
