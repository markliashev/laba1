MAX_VALUE = 10000

def check_values(a, b, c):
     if a == b == 0:
          raise ValueError("ОШИБКА: Коэффициенты А и В равны 0. Выражение не является уравнением.")
     if abs(a)>MAX_VALUE or abs(b)>MAX_VALUE or abs(c)>MAX_VALUE:
          raise ValueError(f"ОШИБКА: Коэффициент вне диапазона. Допустимый диапазон: от -{MAX_VALUE} до {MAX_VALUE}")

def solve(a, b, c):
    check_values(a, b, c)
    if a == 0:
        if b != 0:
            x = int(-c / b)
        return 'линейное', 'отсутствует', x
    else:
            d = b**2 - 4*a*c
    if d > 0:
        x1 = (-b + d**0.5) / (2 * a)
        x2 = (-b - d**0.5) / (2 * a)
        return 'квадратное', d, x1, x2
    elif d == 0:
        x = -b / (2 * a)
        return 'квадратное', d, x