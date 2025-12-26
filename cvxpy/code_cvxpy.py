
# -*- coding: utf-8 -*-

# https://www.cvxpy.org/tutorial/functions/index.html

import cvxpy as cp
import numpy as np
from numpy.random import default_rng
import matplotlib as mpl
mpl.use("Qt5Agg")
import matplotlib.pyplot as plt
%matplotlib qt
plt.style.use(["seaborn-paper"])
plt.rcParams['text.usetex'] = True
plt.rcParams['font.family'] = 'serif'
import multiprocessing as mp

# least-squres
n = 30
p = 20

rng = default_rng(1)
X = rng.standard_normal((n, p))
y = rng.standard_normal(n)

beta = cp.Variable(p) # for matrix variable cp.Variable((3, 2)) like this.

objective = cp.Minimize(cp.sum_squares(y - X @ beta))
prob = cp.Problem(objective)

prob.solve() # verbose=True

print("status:", prob.status) # optimal, unbounded (-inf), infeasible (inf)

print("optimal value:", prob.value)
cp.norm(y - X @ beta, p=2).value ** 2
cp.sum_squares(y - X @ beta).value
sum((y - X @ beta.value) ** 2)

(beta ** 2).value
beta.value ** 2

print("optimal var", beta.value)
np.linalg.inv(X.T @ X) @ X.T @ y

prob.solver_stats.solve_time

# constrained least-squares
n = 30
p = 20

rng = default_rng(1)
X = rng.standard_normal((n, p))
y = rng.standard_normal(n)

beta = cp.Variable(p)

objective = cp.Minimize(cp.sum_squares(y - X @ beta))
constraints = [1 <= beta, beta <= 10] # =, <=, >= 만 됨. Semidefinite matrices 도 지원하니 필요하면 찾아볼 것.
# beta[0] 에만 제약 조건을 걸고 싶다면, [0 <= beta[0], beta[0] <= 10] 으로 하면됨. 또는 간단한 행렬연산으로 넣어줘도 됨 (Ax <= b 처럼.)
prob = cp.Problem(objective, constraints)

prob.solve()
print("status:", prob.status)
print("optimal value:", prob.value)
print("optimal var", beta.value)
print(constraints[0].dual_value)
print(constraints[1].dual_value)

# LASSO
n = 30
p = 20

rng = default_rng(1)
X = rng.standard_normal((n, p))
y = rng.standard_normal(n)

gamma = cp.Parameter(nonneg=True)

beta = cp.Variable(p)

objective = cp.Minimize(cp.sum_squares(y - X @ beta) + gamma * cp.norm(beta, 1))

prob = cp.Problem(objective)

beta_list = []
l1_list = []
sse_list = []
gamma_vals = np.logspace(-4, 6) # 10 ** -4 ~ 10 ** 6

for val in gamma_vals:
    gamma.value = val
    prob.solve()

    sse_list.append(cp.sum_squares(y - X @ beta).value.item())
    l1_list.append(cp.norm(beta, 1).value)
    beta_list.append(beta.value)

fig = plt.figure(figsize=(6, 10), dpi=300, constrained_layout=True)

ax1 = fig.add_subplot(2, 1, 1)
ax1.plot(l1_list, sse_list, linewidth=0.5)
ax1.set_xlabel(r'$\|x\|_1$', fontsize=16)
ax1.set_ylabel(r'$\|Ax-b\|^2$', fontsize=16)
ax1.set_title("Trade-Off Curve for LASSO", fontsize=16)

ax2 = fig.add_subplot(2, 1, 2)
for i in range(p):
    ax2.plot(gamma_vals, [betai[i] for betai in beta_list], linewidth=0.5)
ax2.set_xscale("log")
ax2.set_xlabel(r'$\gamma$', fontsize=16)
ax2.set_ylabel(r'$x_{i}$', fontsize=16)
ax2.set_title(r'Entries of $x$ vs. $\gamma$', fontsize=16)

fig.savefig("./fig1.pdf", dpi=300, format="pdf")

# LASSO with multicore
n = 30
p = 20

rng = default_rng(1)
X = rng.standard_normal((n, p))
y = rng.standard_normal(n)

gamma = cp.Parameter(nonneg=True)

beta = cp.Variable(p)

objective = cp.Minimize(cp.sum_squares(y - X @ beta) + gamma * cp.norm(beta, 1))

prob = cp.Problem(objective)

beta_list = []
l1_list = []
sse_list = []
gamma_vals = np.logspace(-4, 6) # 10 ** -4 ~ 10 ** 6

def solve_problem(val):
    gamma.value = val
    prob.solve()
    return beta.value

def parallel_solve(val):
    return val, solve_problem(val)

if __name__ == '__main__':
    pool = mp.Pool(2) # mp.cpu_count()

    results = pool.map(parallel_solve, gamma_vals)

    pool.close() # 오더 그만
    pool.join() # 모든 생산 끝날 때까지 기다려

    for val, beta_val in results:
        beta_list.append(beta_val)
        sse_list.append(cp.sum_squares(y - X @ beta_val).value.item())
        l1_list.append(cp.norm(beta_val, 1).value)

    fig = plt.figure(figsize=(6, 10), dpi=300, constrained_layout=True)

    ax1 = fig.add_subplot(2, 1, 1)
    ax1.plot(l1_list, sse_list, linewidth=0.5)
    ax1.set_xlabel(r'$\|x\|_1$', fontsize=16)
    ax1.set_ylabel(r'$\|Ax-b\|^2$', fontsize=16)
    ax1.set_title("Trade-Off Curve for LASSO", fontsize=16)

    ax2 = fig.add_subplot(2, 1, 2)
    for i in range(p):
        ax2.plot(gamma_vals, [betai[i] for betai in beta_list], linewidth=0.5)
    ax2.set_xscale("log")
    ax2.set_xlabel(r'$\gamma$', fontsize=16)
    ax2.set_ylabel(r'$x_{i}$', fontsize=16)
    ax2.set_title(r'Entries of $x$ vs. $\gamma$', fontsize=16)

    fig.savefig("./fig2.pdf", dpi=300, format="pdf")
