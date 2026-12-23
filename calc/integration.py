import math

MAX_STEPS = 100000
DIGITS = 4

def func_ratio(x):
    return x / (x + 1)


def func_root(x):
    return math.sqrt(x * x + 1)

FUNCTIONS = {
    "ratio": func_ratio,
    "root": func_root,}

def integrate(func, start, end, steps):
    if start > end:
        raise ValueError("нижний предел больше верхнего")
    if start == end:
        return 0.0 
    h = (end - start) / steps
    result = 0
    for i in range(steps):
        x = start + i * h
        result += func(x) * h
    return result