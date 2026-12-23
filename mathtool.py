import math
import sys
from calc import equation
from cli import build_parser
from calc import stats
from calc import series
from calc import integration

def handle_solve(args):
    if args.a is not None or args.b is not None or args.c is not None:
        if args.a is None or args.b is None or args.c is None:
            raise ValueError("укажите все три коэффициента либо ни одного")
        a, b, c = args.a, args.b, args.c
    else:
        try:
            a = int(input('Введите A: '))
            b = int(input('Введите B: '))
            c = int(input('Введите C: '))
        except ValueError:
            raise ValueError("коэффициент не является целым числом")

    kind, d, roots = equation.solve(a, b, c)

    if kind == "линейное":
        print('Уравнение линейное')
        print(f"x = {roots[0]:.3f}")
    else:
        print('Уравнение квадратное')
        print('D =', d)
        if len(roots) == 2:
            print(f"x1 = {roots[0]:.3f}")
            print(f"x2 = {roots[1]:.3f}")
        elif len(roots) == 1:
            print(f"x = {roots[0]:.3f}")
        else:
            print('Действительных корней нет')
    
    return 0

def handle_stats(args):
    if args.input is None:
        print("Введите числа:")
        try:
                numbers = stats.read_numbers(args.input)
        except (ValueError, OSError) as error:
                print(f"ОШИБКА: {error}")
                print("Введите числа:")
        for label, function, form in stats.REPORT:
                value = function(numbers)
                if value is None:
                    print(f"{label}: НЕ СУЩЕСТВУЕТ")
                else:
                    print(f"{label}: {value:{form}}")
        print()
        print("Введите числа:")
    else:
        numbers = stats.read_numbers(args.input)
        for label, function, form in stats.REPORT:
            value = function(numbers)
            if value is None:
                print(f"{label}: НЕ СУЩЕСТВУЕТ")
            else:
                print(f"{label}: {value:{form}}")
    return 0

def handle_series(args):
    term_func, formula = series.FORMULAS[args.func]
    if args.terms is not None:
        if not (1 <= args.terms <= series.MAX_TERMS):
            raise ValueError("количество слагаемых вне диапазона")
        count = args.terms
        total = series.sum_by_terms(term_func, count)
    else:
        eps = args.eps
        if not (math.isfinite(eps) and 0 < eps <= series.MAX_EPS):
            raise ValueError("точность вне диапазона")
        total, count = series.sum_by_eps(term_func, eps)
    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {total:.{series.DIGITS}f}")
    return 0

def handle_integrate(args):
    integration.FUNCTIONS[args.func]
    if not (1 <= args.steps <= integration.MAX_STEPS):
        raise ValueError(f"число шагов вне диапазона. Максимум {integration.MAX_STEPS}")
    result = integration.integrate(integration.FUNCTIONS[args.func], args.start, args.to, args.steps)
    print(f"Интеграл: {round(result,integration.DIGITS)}")
    return 0

def main(argv):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    try:
        if args.command == "solve":
            return handle_solve(args)
        elif args.command == "stats":
            return handle_stats(args)
        elif args.command == "series":
            return handle_series(args)
        elif args.command == "integrate":
            return handle_integrate(args)
        else:
            print(f'Ошибка: команда {args.command} не реализована', file=sys.stderr)
            return 1
    except (ValueError, OSError) as error:
        print(f'ОШИБКА: {error}', file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))