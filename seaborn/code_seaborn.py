
# -*- coding: utf-8 -*-
# seaborn notes.
# Cell-based script (`# %%`): run cells in the VS Code / Jupyter interactive window
# or IPython, from the project root. Example datasets are downloaded on first use.

# %% Setup
import numpy as np
from numpy.random import default_rng
import pandas as pd
import scipy as sp
import matplotlib as mpl
import matplotlib.pyplot as plt
# Backend: use `%matplotlib inline` / `%matplotlib qt` in IPython (see Matplotlib notes)
import seaborn as sns
sns.set_theme(style="ticks", context="paper") # replaces plt.style.use("seaborn-paper")


# %% relplot (line)
dots = sns.load_dataset("dots")
dots.head()
sns.relplot(
    data=dots, kind="line",
    x="time", y="firing_rate", col="align",
    hue="choice", size="coherence", style="choice",
    facet_kws=dict(sharex=False)
)


# %% tips dataset
tips = sns.load_dataset("tips")
sns.relplot(
    data=tips,
    x="total_bill", y="tip", col="time",
    hue="smoker", style="smoker", size="size",
)

sns.lmplot(data=tips, x="total_bill", y="tip", col="time", hue="smoker")

sns.displot(data=tips, x="total_bill", col="time", kde=True)

sns.displot(data=tips, kind="ecdf", x="total_bill", col="time", hue="smoker", rug=True)

sns.catplot(data=tips, kind="swarm", x="day", y="total_bill", hue="smoker")

sns.catplot(data=tips, kind="violin", x="day", y="total_bill", hue="smoker", split=True)

sns.catplot(data=tips, kind="bar", x="day", y="total_bill", hue="smoker", errorbar=("ci", 95)) # `errorbar` replaces `ci` (seaborn >= 0.12)


# %% penguins dataset
penguins = sns.load_dataset("penguins")
sns.jointplot(data=penguins, x="flipper_length_mm", y="bill_length_mm", hue="species")

sns.pairplot(data=penguins, hue="species")


sns.relplot(
    data=penguins,
    x="bill_length_mm", y="bill_depth_mm", hue="body_mass_g"
)

# %% customizing a FacetGrid
sns.set_theme(style="ticks", font_scale=1.25)
g = sns.relplot(
    data=penguins,
    x="bill_length_mm", y="bill_depth_mm", hue="body_mass_g",
    palette="crest", marker="x", s=100,
)
g.set_axis_labels("Bill length (mm)", "Bill depth (mm)", labelpad=10)
g.legend.set_title("Body mass (g)")
g.figure.set_size_inches(6.5, 4.5)
g.ax.margins(.15)
g.despine(trim=True)
sns.set_theme(style="ticks", context="paper") # reset theme

# %% axes-level functions inside a Matplotlib figure (ax=...)
fig, axes = plt.subplots(1, 2, figsize=(8, 3), layout="constrained")
sns.histplot(data=penguins, x="flipper_length_mm", hue="species", element="step", ax=axes[0])
sns.boxplot(data=penguins, x="species", y="body_mass_g", hue="species", ax=axes[1]) # palette needs hue (seaborn >= 0.13)
sns.move_legend(axes[0], "upper left", frameon=False) # move an existing legend

# %% correlation heatmap
corr = penguins.select_dtypes("number").corr()
mask = np.triu(np.ones_like(corr, dtype=bool)) # hide the upper triangle
fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="vlag", vmin=-1, vmax=1, square=True, ax=ax)

# %% seaborn.objects interface (seaborn >= 0.12): composable, grammar-of-graphics style
import seaborn.objects as so
(
    so.Plot(tips, x="total_bill", y="tip", color="smoker")
    .facet(col="time")
    .add(so.Dot(alpha=0.6))
    .add(so.Line(), so.PolyFit(order=1))
    .label(x="Total bill ($)", y="Tip ($)")
    .show() # in notebooks the Plot object renders itself; .save("path.pdf") to write a file
)


# %% Dimensionality reduction: PCA, t-SNE, UMAP
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
import umap # conda/pip package name: umap-learn

features = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
df = penguins.dropna(subset=features + ["sex"]).reset_index(drop=True)
X = StandardScaler().fit_transform(df[features]) # scale features before PCA / t-SNE / UMAP

pca = PCA(n_components=2)
# t-SNE: perplexity must be < n_samples; UMAP: random_state -> reproducible but single-threaded
embeddings = {
    "PCA": pca.fit_transform(X),
    "t-SNE": TSNE(n_components=2, perplexity=30, random_state=0).fit_transform(X),
    "UMAP": umap.UMAP(n_components=2, n_neighbors=15, min_dist=0.1, random_state=0).fit_transform(X),
}

# Long-format DataFrame: one row per (sample, method) -> facet by method
emb_df = pd.concat(
    [
        df[["species", "sex"]].assign(method=name, dim1=emb[:, 0], dim2=emb[:, 1])
        for name, emb in embeddings.items()
    ],
    ignore_index=True,
)

g = sns.relplot(
    data=emb_df, x="dim1", y="dim2", col="method",
    hue="species", style="sex", s=20, alpha=0.8,
    height=3.5, facet_kws=dict(sharex=False, sharey=False),
)
g.set_titles("{col_name}")
g.set(xticks=[], yticks=[])

# %% PCA: explained variance and loadings
pca_full = PCA().fit(X)
pcs = [f"PC{i + 1}" for i in range(pca_full.n_components_)]

fig, axes = plt.subplots(1, 2, figsize=(9, 3.5), layout="constrained")
evr = pd.DataFrame({"PC": pcs, "explained_variance_ratio": pca_full.explained_variance_ratio_})
sns.barplot(data=evr, x="PC", y="explained_variance_ratio", color="steelblue", ax=axes[0])
axes[0].bar_label(axes[0].containers[0], fmt="%.2f")

loadings = pd.DataFrame(pca_full.components_.T, index=features, columns=pcs)
sns.heatmap(loadings, annot=True, fmt=".2f", cmap="vlag", center=0, ax=axes[1])
axes[1].set_title("PCA loadings")

# %% PCA scores with the first PCs in a pairplot
scores = pd.DataFrame(pca_full.transform(X)[:, :3], columns=pcs[:3]).assign(species=df["species"])
sns.pairplot(data=scores, hue="species", corner=True)
