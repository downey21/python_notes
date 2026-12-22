
# -*- coding: utf-8 -*-
# multiprocessing notes.
# Run as a script from the project root: python multiprocessing/code_multiprocessing.py
#
# Caveats:
# - Start method: macOS / Windows use "spawn" (Linux: "forkserver" since Python 3.14, "fork" before).
#   With spawn, each worker re-imports this file, so code that starts workers must sit under
#   `if __name__ == '__main__':`, and worker functions must be defined at module top level.
# - Pools started from an interactive window / notebook fail to find functions defined there
#   (AttributeError: Can't get attribute ...). Run this file as a script, or put the worker
#   functions in a separate module and import them.
# - Processes help CPU-bound work. For I/O-bound work (downloads, file reads), threads are
#   simpler and cheaper: concurrent.futures.ThreadPoolExecutor (see the end of this file).

import multiprocessing as mp
import os
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from functools import partial

from tqdm import tqdm

def square(x):
    return x ** 2

def square_sum(x, y):
    return x ** 2 + y ** 2

def power(x, p):
    return x ** p

def slow_square(x):
    time.sleep(0.1)
    return x ** 2

input_values = [1, 2, 3]

# %% Pool.map
if __name__ == '__main__':
    pool = mp.Pool(2) # mp.cpu_count()

    results = pool.map(square, input_values)

    pool.close() # stop accepting new tasks
    pool.join() # wait until all workers have finished

    print(results)

# %% Pool.map_async
if __name__ == '__main__':
    pool = mp.Pool(2) # mp.cpu_count()

    results_async = pool.map_async(square, input_values) # returns immediately

    results = results_async.get() # blocks until the results are ready

    pool.close() # stop accepting new tasks
    pool.join() # wait until all workers have finished

    print(results)

# %% Pool.starmap: functions with multiple arguments
if __name__ == '__main__':
    pool = mp.Pool(2) # mp.cpu_count()

    results = pool.starmap(square_sum, [(1, 1), (2, 2), (3, 3)])

    pool.close() # stop accepting new tasks
    pool.join() # wait until all workers have finished

    print(results)


# %% Pool.starmap_async
if __name__ == '__main__':
    pool = mp.Pool(2) # mp.cpu_count()

    results_async = pool.starmap_async(square_sum, [(1, 1), (2, 2), (3, 3)])

    results = results_async.get()

    pool.close() # stop accepting new tasks
    pool.join() # wait until all workers have finished

    print(results)

# %% Pool as a context manager (preferred): the pool is cleaned up automatically
if __name__ == '__main__':
    print(os.cpu_count()) # number of CPUs (os.process_cpu_count() in Python >= 3.13 respects CPU affinity)

    with mp.Pool(processes=2) as pool: # processes=None -> os.cpu_count()
        results = pool.map(square, range(10), chunksize=5) # chunksize: fewer, bigger batches for many small tasks
    # note: leaving the `with` block calls terminate(), so collect results inside it

    print(results)

# %% Fixed extra arguments with functools.partial (lambdas cannot be pickled)
if __name__ == '__main__':
    with mp.Pool(2) as pool:
        results = pool.map(partial(power, p=3), input_values) # power(x, p=3)

    print(results)

# %% imap / imap_unordered + tqdm progress bar
if __name__ == '__main__':
    with mp.Pool(2) as pool:
        # imap: lazy iterator, results in input order
        results = list(tqdm(pool.imap(slow_square, range(20)), total=20))
        # imap_unordered: results as soon as each one finishes (order not preserved)
        results_unordered = list(tqdm(pool.imap_unordered(slow_square, range(20)), total=20))

    print(results)
    print(sorted(results_unordered))

# %% concurrent.futures.ProcessPoolExecutor: modern high-level API
if __name__ == '__main__':
    with ProcessPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(square, input_values)) # like Pool.map
        results2 = list(executor.map(square_sum, [1, 2, 3], [1, 2, 3])) # multiple iterables, like starmap

    print(results)
    print(results2)

# %% submit + as_completed: one future per task, handle results as they finish
if __name__ == '__main__':
    with ProcessPoolExecutor(max_workers=2) as executor:
        futures = {executor.submit(slow_square, x): x for x in range(5)}
        for future in as_completed(futures):
            x = futures[future]
            print(x, future.result()) # .result() re-raises any exception from the worker

# %% ThreadPoolExecutor: same API with threads, for I/O-bound tasks (also works in notebooks)
if __name__ == '__main__':
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=8) as executor:
        results = list(executor.map(slow_square, range(16)))
    print(results, f"{time.perf_counter() - start:.2f} s") # ~0.2 s instead of ~1.6 s sequentially
