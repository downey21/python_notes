
# -*- coding: utf-8 -*-

import numpy as np
from numpy.random import default_rng
import scipy as sp

# constant
np.inf
np.NINF
np.nan
np.e
np.pi

# basic function
np.exp(1)
np.sqrt(4)
np.log(np.e)
np.log2(2)
np.log10(10)
np.sin(np.pi / 2)
np.round(1.3)

# random number
rng = default_rng(123)
rng.standard_normal(10)
rng.normal(10, 1, 10)
rng.uniform(1, 3, 10)

# quantile
np.quantile(rng.standard_normal(100000), 0.5)
np.quantile(rng.standard_normal(100000), 0.025)

np.nanquantile(rng.standard_normal(100000), 0.5)
np.nanquantile(rng.standard_normal(100000), 0.025)

sp.stats.norm.ppf(0.5)
sp.stats.norm.ppf(0.025)

sp.stats.norm.cdf(0)

# ndarray
x = np.array([1, 2, 3], dtype=np.int32)
x.shape
x.dtype

y = np.array([1, 2, 3])
y.shape
y.dtype

z = np.array([1.0, 2, 3])
z.shape
z.dtype

# asarray
l = [1, 2, 3]
np.array(l)
np.asarray(l)

# range
np.arange(2, 10, 2)
np.linspace(2, 10, 10)

# check
l = np.array([np.nan, np.inf, 3])
l
np.isnan(l)
np.isinf(l)
np.isfinite(l)

#  isclose
l = np.array([np.sqrt(2) ** 2, 2, 3])
l == 2
np.equal(l, 2)
np.isclose(l, 2)

# concatenate
np.concatenate((x, y))
np.concatenate((x, y)).dtype

# stack
np.vstack((x, y))
np.hstack((x, y))

# filter
y[y >=2]
y[(y >=2) & (y < 3)]

# basic operation
x.mean()
np.nanmean(x)
x.max()
x.argmax()
x[x.argmax()]
x.sum()
x.std() # be careful!
np.sqrt(((x - x.mean()) ** 2).sum() / len(x))

# unique
np.unique(x)

# special
np.zeros(3)
np.zeros((3, 3))

np.ones(3)
np.ones((3, 3))

np.eye(3)

# example matrix
A = np.arange(6).reshape(3, 2)
print(A)
B = A + 1

# norm
np.linalg.norm(A, ord="fro")
np.sqrt((A ** 2).sum())

# item (copy element)
x.item(0)
A.item((1, 1))

# copy
w = y.copy()
w
y

# fill
y
y.fill(0)
y
w

# rep
np.repeat(x, 3)
np.tile(x, 3)

# reverse
x
x[::-1]

# sort
x = np.array([3, 1, 2])
x.sort()
x[::-1]

# diag
x = np.array([1, 2])
temp = np.diag(x)
temp
np.diagonal(temp)

# tolist (list() 대신 .tolist 쓰자)
x.tolist()
A.tolist()
np.array(1).tolist()

# edit (.itemset이 빠르다)
z
z[2] = 999
z
z.itemset(2, 888)
z

# order
A.ravel(order = "C")
np.ravel(A, order = "C")
np.ravel(A, order = "F")

np.arange(6).reshape(3, 2, order = "F")

# transpose
A.T
A.transpose()
np.transpose(A)

# hamadard product
A * B

# matrix multiplication
A @ B.T
np.matmul(A, B.T)
np.dot(A, B.T)
A.dot(B.T)

# correlation, cov
x = np.array([1, 2, 4, 5])
y = np.array([5, 2, 1, 3])

np.corrcoef(x, y, rowvar=True)[0, 1] # pearson
sp.stats.pearsonr(x, y)

np.corrcoef(np.argsort(x), np.argsort(y))[0, 1] # spearman; 왠만하면 scipy 쓰자
sp.stats.spearmanr(x, y)

np.cov(x, y)
x.std() ** 2 # Be careful

# einstein summation
A

# np.einsum('ii->i', A) # error
np.diagonal(A)
A.diagonal()

# np.einsum('ii->', A) # error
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

# matrix
A = np.array([[8, 2], [3, 4]])
B = np.eye(2)
S = np.array([[8, 2], [2, 4]])

np.kron(B, A)

np.linalg.matrix_rank(A)

np.linalg.det(A)

np.linalg.inv(A)
np.linalg.pinv(A)

np.linalg.svd(A, compute_uv=False)
svd = np.linalg.svd(A)
svd[1]

np.linalg.eig(A)

np.linalg.eig(A)[0]
np.linalg.eigvals(A)

np.linalg.svd(S, compute_uv=False) # for symm., same.
np.linalg.eigvals(S)

np.linalg.cond(A)
svd[1][0] / svd[1][1]

# save
x = np.array([[1, 2], [3, 4]])
np.save("x.npy", x)

x_load = np.load("x.npy")
x_load

