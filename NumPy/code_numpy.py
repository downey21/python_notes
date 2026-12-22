
# -*- coding: utf-8 -*-
# NumPy notes.
# Cell-based script (`# %%`): run cells in the VS Code / Jupyter interactive window
# or IPython, from the project root.
# NumPy 2.x: scalars print with their type, e.g. np.float64(1.0); use float(x) / x.item() for plain Python.

# %% Setup
import numpy as np
from numpy.random import default_rng
import scipy as sp # submodules (sp.stats, sp.linalg, ...) load lazily on first access

# %% constant
np.inf
-np.inf # np.NINF was removed in NumPy 2.0
np.nan
np.e
np.pi

# %% basic function
np.exp(1)
np.sqrt(4)
np.log(np.e)
np.log2(2)
np.log10(10)
np.sin(np.pi / 2)
np.round(1.3)
np.round([0.5, 1.5, 2.5]) # round half to even -> [0., 2., 2.]

# %% random number
rng = default_rng(123) # Generator API; prefer over legacy np.random.seed / np.random.rand
rng.standard_normal(10)
rng.normal(10, 1, 10)
rng.uniform(1, 3, 10)
rng.integers(0, 10, size=5) # high is exclusive
rng.choice([1, 2, 3], size=5, replace=True)
rng.permutation(5)

# %% quantile
np.quantile(rng.standard_normal(100000), 0.5)
np.quantile(rng.standard_normal(100000), 0.025)

np.nanquantile(rng.standard_normal(100000), 0.5)
np.nanquantile(rng.standard_normal(100000), 0.025)

sp.stats.norm.ppf(0.5)
sp.stats.norm.ppf(0.025)

sp.stats.norm.cdf(0)

# %% ndarray
x = np.array([1, 2, 3], dtype=np.int32)
x.shape
x.dtype

y = np.array([1, 2, 3])
y.shape
y.dtype

z = np.array([1.0, 2, 3])
z.shape
z.dtype

# %% asarray
l = [1, 2, 3]
np.array(l) # always copies
np.asarray(l) # no copy if the input is already an ndarray of the right dtype

# %% range
np.arange(2, 10, 2)
np.linspace(2, 10, 10)

# %% check
l = np.array([np.nan, np.inf, 3])
l
np.isnan(l)
np.isinf(l)
np.isfinite(l)

# %% isclose
l = np.array([np.sqrt(2) ** 2, 2, 3])
l == 2
np.equal(l, 2)
np.isclose(l, 2)
np.allclose(l[:2], 2) # single bool

# %% concatenate
np.concatenate((x, y))
np.concatenate((x, y)).dtype

# %% stack
np.vstack((x, y))
np.hstack((x, y))
np.stack((x, y), axis=1) # new axis

# %% filter
y[y >=2]
y[(y >=2) & (y < 3)]
np.where(y >= 2, y, 0) # vectorized if-else

# %% basic operation
x.mean()
np.nanmean(x)
x.max()
x.argmax()
x[x.argmax()]
x.sum()
x.std() # be careful! ddof=0 (population SD), unlike R's sd()
np.sqrt(((x - x.mean()) ** 2).sum() / len(x))
x.std(ddof=1) # sample SD
np.sqrt(((x - x.mean()) ** 2).sum() / (len(x) - 1))

# %% unique
np.unique(x)
np.unique(np.array([1, 1, 2, 3, 3, 3]), return_counts=True)

# %% special
np.zeros(3)
np.zeros((3, 3))

np.ones(3)
np.ones((3, 3))

np.eye(3)

np.full((2, 3), 7)

# %% example matrix
A = np.arange(6).reshape(3, 2)
print(A)
B = A + 1

# %% broadcasting
A - A.mean(axis=0) # (3, 2) - (2,) -> column-centered
A - A.mean(axis=1, keepdims=True) # (3, 2) - (3, 1) -> row-centered
x[:, np.newaxis] * y[np.newaxis, :] # outer product via broadcasting; same as np.outer(x, y)

# %% norm
np.linalg.norm(A, ord="fro")
np.sqrt((A ** 2).sum())

# %% item (copy element)
x.item(0)
A.item((1, 1))

# %% copy
w = y.copy()
w
y

# %% fill
y
y.fill(0)
y
w

# %% rep
np.repeat(x, 3)
np.tile(x, 3)

# %% reverse
x
x[::-1]

# %% sort
x = np.array([3, 1, 2])
np.sort(x) # returns a sorted copy
np.argsort(x) # indices that would sort x
x.sort() # in place
x[::-1]

# %% diag
x = np.array([1, 2])
temp = np.diag(x)
temp
np.diagonal(temp)

# %% tolist (prefer .tolist() over list(): converts elements to Python scalars, recursively)
x.tolist()
A.tolist()
np.array(1).tolist()

# %% edit
z
z[2] = 999
z
# z.itemset(2, 888) was removed in NumPy 2.0; use indexing
z[2] = 888
z

# %% order
A.ravel(order = "C")
np.ravel(A, order = "C")
np.ravel(A, order = "F")

np.arange(6).reshape(3, 2, order = "F")

# %% transpose
A.T
A.transpose()
np.transpose(A)

# %% hadamard product
A * B

# %% matrix multiplication
A @ B.T
np.matmul(A, B.T)
np.dot(A, B.T)
A.dot(B.T)

# %% correlation, cov
x = np.array([1, 2, 4, 5])
y = np.array([5, 2, 1, 3])

np.corrcoef(x, y, rowvar=True)[0, 1] # pearson
sp.stats.pearsonr(x, y)

np.corrcoef(sp.stats.rankdata(x), sp.stats.rankdata(y))[0, 1] # spearman = pearson on ranks; prefer scipy
sp.stats.spearmanr(x, y)
# note: np.argsort(x) gives sorting indices, not ranks (ranks = np.argsort(np.argsort(x)), without tie handling)

np.cov(x, y) # ddof=1 by default
x.std() ** 2 # Be careful: ddof=0, differs from np.cov
x.var(ddof=1)

# %% einstein summation
A

# np.einsum('ii->i', A) # error: 'ii' needs a square matrix (A is 3x2)
np.diagonal(A)
A.diagonal()

# np.einsum('ii->', A) # error: same reason
np.trace(A)
A.trace()

np.einsum('ij->', A)
np.sum(A)
A.sum()

np.einsum('ij->ji', A)
np.transpose(A)
A.T

np.einsum('ij->j', A)
np.sum(A, axis = 0)
A.sum(0)

np.einsum('ij->i', A)
np.sum(A, axis = 1)
A.sum(1)

B

np.einsum('ik,kj->ij', A, B.T)
A @ B.T

np.einsum('ij,ij->', A, B)
(A * B).sum()

# %% matrix
A = np.array([[8, 2], [3, 4]])
B = np.eye(2)
S = np.array([[8, 2], [2, 4]])
b = np.array([1, 2])

np.kron(B, A)

np.linalg.matrix_rank(A)

np.linalg.det(A)

np.linalg.inv(A)
np.linalg.pinv(A)

np.linalg.solve(A, b) # solves Ax = b; faster and more accurate than inv(A) @ b
np.linalg.inv(A) @ b

np.linalg.svd(A, compute_uv=False)
svd = np.linalg.svd(A) # named tuple: svd.U, svd.S, svd.Vh
svd[1]
svd.S

np.linalg.eig(A) # named tuple: .eigenvalues, .eigenvectors

np.linalg.eig(A)[0]
np.linalg.eigvals(A)

np.linalg.svd(S, compute_uv=False) # for symm. positive semidefinite, same.
np.linalg.eigvals(S)
np.linalg.eigh(S) # for symmetric / Hermitian matrices: real, sorted (ascending) eigenvalues

np.linalg.cond(A)
svd[1][0] / svd[1][1]

# %% save
x = np.array([[1, 2], [3, 4]])
np.save("NumPy/x.npy", x) # path relative to the project root

x_load = np.load("NumPy/x.npy")
x_load

