
# -*- coding: utf-8 -*-
# cvxpy notes.
# Cell-based script (`# %%`): run cells in the VS Code / Jupyter interactive window
# or IPython, from the project root.

# https://www.cvxpy.org/tutorial/functions/index.html

# %% Setup
import cvxpy as cp
import numpy as np
from numpy.random import default_rng
import matplotlib as mpl
import matplotlib.pyplot as plt
# Backend: use `%matplotlib inline` / `%matplotlib qt` in IPython (see Matplotlib notes)
plt.style.use("seaborn-v0_8-paper") # "seaborn-paper" was removed in Matplotlib 3.8
# plt.rcParams['text.usetex'] = True # needs a LaTeX installation; built-in mathtext renders $...$ without it
plt.rcParams['font.family'] = 'serif'
plt.rcParams['mathtext.fontset'] = 'cm' # Computer Modern math, LaTeX look without LaTeX
import multiprocessing as mp

cp.installed_solvers() # e.g. CLARABEL, OSQP, SCS, HIGHS; choose with prob.solve(solver=cp.CLARABEL)

# %% least-squares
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
np.linalg.inv(X.T @ X) @ X.T @ y # closed form (textbook)
np.linalg.lstsq(X, y, rcond=None)[0] # numerically preferred

prob.solver_stats.solve_time

# %% constrained least-squares
n = 30
p = 20

rng = default_rng(1)
X = rng.standard_normal((n, p))
y = rng.standard_normal(n)

beta = cp.Variable(p)

objective = cp.Minimize(cp.sum_squares(y - X @ beta))
constraints = [1 <= beta, beta <= 10] # only ==, <=, >= are allowed (no strict <, >). Semidefinite constraints (>> 0) are also supported.
# To constrain only beta[0]: [0 <= beta[0], beta[0] <= 10]. Matrix forms such as A @ beta <= b also work.
prob = cp.Problem(objective, constraints)

prob.solve()
print("status:", prob.status)
print("optimal value:", prob.value)
print("optimal var", beta.value)
print(constraints[0].dual_value)
print(constraints[1].dual_value)

# %% LASSO
n = 30
p = 20

rng = default_rng(1)
X = rng.standard_normal((n, p))
y = rng.standard_normal(n)

gamma = cp.Parameter(nonneg=True) # Parameter: re-solve with new values without rebuilding the problem

beta = cp.Variable(p)

objective = cp.Minimize(cp.sum_squares(y - X @ beta) + gamma * cp.norm(beta, 1))

prob = cp.Problem(objective)
prob.is_dpp() # True -> repeated solves reuse the compiled problem (fast)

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

fig = plt.figure(figsize=(6, 10), dpi=300, layout="constrained")

ax1 = fig.add_subplot(2, 1, 1)
ax1.plot(l1_list, sse_list, linewidth=0.5)
ax1.set_xlabel(r'$\|x\|_1$', fontsize=16)
ax1.set_ylabel(r'$\|Ax-b\|^2$', fontsize=16)
ax1.set_title("Trade-Off Curve for LASSO", fontsize=16)

ax2 = fig.add_subplot(2, 1, 2)
ax2.plot(gamma_vals, np.array(beta_list), linewidth=0.5) # (n_gamma, p): one line per coefficient
ax2.set_xscale("log")
ax2.set_xlabel(r'$\gamma$', fontsize=16)
ax2.set_ylabel(r'$x_{i}$', fontsize=16)
ax2.set_title(r'Entries of $x$ vs. $\gamma$', fontsize=16)

fig.savefig("cvxpy/fig1.pdf", format="pdf") # path relative to the project root

# %% LASSO with multicore
# Caveats:
# - macOS/Windows use the "spawn" start method: each worker re-imports this file, so all
#   unguarded top-level code above runs again in every worker. Keep heavy code under
#   `if __name__ == "__main__":` (or in a separate module) in real scripts.
# - Functions defined in an interactive window / notebook cannot be sent to spawned workers;
#   run this part as a script: python cvxpy/code_cvxpy.py
# - For a parameter sweep like this, the sequential DPP loop above is often fast enough.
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
    with mp.Pool(2) as pool: # mp.cpu_count(); the context manager terminates the pool on exit
        results = pool.map(parallel_solve, gamma_vals) # map blocks until all results are ready
    # without `with`: pool.close() (no new tasks) then pool.join() (wait for workers to finish)

    for val, beta_val in results:
        beta_list.append(beta_val)
        sse_list.append(cp.sum_squares(y - X @ beta_val).value.item())
        l1_list.append(cp.norm(beta_val, 1).value)

    fig = plt.figure(figsize=(6, 10), dpi=300, layout="constrained")

    ax1 = fig.add_subplot(2, 1, 1)
    ax1.plot(l1_list, sse_list, linewidth=0.5)
    ax1.set_xlabel(r'$\|x\|_1$', fontsize=16)
    ax1.set_ylabel(r'$\|Ax-b\|^2$', fontsize=16)
    ax1.set_title("Trade-Off Curve for LASSO", fontsize=16)

    ax2 = fig.add_subplot(2, 1, 2)
    ax2.plot(gamma_vals, np.array(beta_list), linewidth=0.5)
    ax2.set_xscale("log")
    ax2.set_xlabel(r'$\gamma$', fontsize=16)
    ax2.set_ylabel(r'$x_{i}$', fontsize=16)
    ax2.set_title(r'Entries of $x$ vs. $\gamma$', fontsize=16)

    fig.savefig("cvxpy/fig2.pdf", format="pdf")
