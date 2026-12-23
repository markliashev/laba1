import math

MAX_VALUE = 10000

def check_coefficients(coefficients):
    for name, value in coefficients.items():
        if abs(value) > MAX_VALUE:
            raise ValueError(f"коэффициент {name} вне допустимого диапазона. Допустимый диапазон: от -{MAX_VALUE} до {MAX_VALUE}.")

def solve(a, b, c):
    check_coefficients({"A": a, "B": b, "C": c})

    if a == 0:
        if b == 0:
            raise ValueError("это не уравнение")
        x = -c / b
        return "линейное", None, [x]

    d = b * b - 4 * a * c

    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        return "квадратное", d, [x1, x2]
    elif d == 0:
        x = -b / (2 * a)
        return "квадратное", d, [x]
    else:
        return "квадратное", d, []