from functools import wraps
from time import perf_counter

def print_results(func):
    def wrapper():
        solution: tuple[int, int] = func()
        
        print(f"Solution to puzzle 1: {solution[0]}")
        print(f"Solution to puzzle 2: {solution[1]}")

    return wrapper

def timer(func):
    @wraps(func)
    def wrapper_timer(*args, **kwargs):
        tic = perf_counter()
        value = func(*args, **kwargs)
        toc = perf_counter()
        elapsed_time = toc - tic
        print(f"Elapsed time: {elapsed_time:0.4f} seconds")
        return value
    return wrapper_timer