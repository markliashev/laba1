import sys
import math



def solve_linear(b, c):
   
    if b != 0:
        print("Уравнение линейное")
        x = int(-c / b)
        print(f"x = {x:.3f}")
    else:
        
        print("ОШИБКА: это не уравнение, неизвестное отсутствует", file=sys.stderr)
        sys.exit(1)


def solve_quadratic(a, b, c):
    
    print("Уравнение квадратное")

    d = b * b - 4 * a * c
    print(f"D = {d}")

    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        print(f"x1 = {x1:.3f}")
        print(f"x2 = {x2:.3f}")
    elif d == 0:
        x = -b / (2 * a)
        print(f"x = {x:.3f}")
    else:
        print("Действительных корней нет")


def validate_range(a, b, c, MAX_VALUE):
    if abs(a) > MAX_VALUE or abs(b) > MAX_VALUE or abs(c) > MAX_VALUE:
        print(f"ОШИБКА: значение вне допустимого диапазона. Допустимый диапазон от {MAX_VALUE*(-1)} до {MAX_VALUE}", file=sys.stderr)
        sys.exit(1)


def solve(a, b, c, MAX_VALUE):
    validate_range(a, b, c, MAX_VALUE)
    if a == 0:
        solve_linear(b, c)
    else:
        solve_quadratic(a, b, c)
    sys.exit(0)