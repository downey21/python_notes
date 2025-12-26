
# -*- coding: utf-8 -*-

import multiprocessing as mp

def square(x):
    return x ** 2

def square_sum(x, y):
    return x ** 2 + y ** 2

input_values = [1, 2, 3]

if __name__ == '__main__':
    pool = mp.Pool(2) # mp.cpu_count()

    results = pool.map(square, input_values)

    pool.close() # 오더 그만
    pool.join() # 모든 생산 끝날 때까지 기다려

    print(results)

if __name__ == '__main__':
    pool = mp.Pool(2) # mp.cpu_count()

    results_async = pool.map_async(square, input_values)

    results = results_async.get()

    pool.close() # 오더 그만
    pool.join() # 모든 생산 끝날 때까지 기다려

    print(results)

if __name__ == '__main__':
    pool = mp.Pool(2) # mp.cpu_count()

    results = pool.starmap(square_sum, [(1, 1), (2, 2), (3, 3)])

    pool.close() # 오더 그만
    pool.join() # 모든 생산 끝날 때까지 기다려

    print(results)


if __name__ == '__main__':
    pool = mp.Pool(2) # mp.cpu_count()

    results_async = pool.starmap_async(square_sum, [(1, 1), (2, 2), (3, 3)])

    results = results_async.get()

    pool.close() # 오더 그만
    pool.join() # 모든 생산 끝날 때까지 기다려

    print(results)