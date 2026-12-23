import argparse
from calc import series
from calc import integration

def build_parser():
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="mathtool — решение уравнений и обработка числовых рядов",
        allow_abbrev=False)
    subparsers = parser.add_subparsers(dest="command")

    solve_parser = subparsers.add_parser(
        "solve",
        help="решение уравнения A*x^2 + B*x + C = 0",
        allow_abbrev=False)
    solve_parser.add_argument("-a", type=int, help="коэффициент A")
    solve_parser.add_argument("-b", type=int, help="коэффициент B")
    solve_parser.add_argument("-c", type=int, help="коэффициент C")

    stats_parser = subparsers.add_parser(
        "stats",
        help="показатели последовательности чисел",
        allow_abbrev=False)
    stats_parser.add_argument("--input", help="имя файла с числами (без него — стандартный ввод)")

    series_parser = subparsers.add_parser(
        "series",
        help="сумма знакочередующегося ряда",
        allow_abbrev=False)
    series_parser.add_argument("--func", required=True, choices=sorted(series.FORMULAS), help="имя ряда")
    group = series_parser.add_mutually_exclusive_group(required=True) 
    group.add_argument("--eps", type=float, help=f"точность (0 < eps <= {series.MAX_EPS})")
    group.add_argument("--terms", type=int, help=f"количество слагаемых от 1 до {series.MAX_TERMS}.")  

    integrate_parser = subparsers.add_parser(
        "integrate",
        help="численное интегрирование методом левых прямоугольников",
        allow_abbrev=False)
    integrate_parser.add_argument("--func", required=True, choices=sorted(integration.FUNCTIONS), help="имя функции")
    integrate_parser.add_argument("--from", dest="start", type=float, required=True,
                                  help="нижний предел интегрирования")
    integrate_parser.add_argument("--to", type=float, required=True,
                                  help="верхний предел интегрирования")
    integrate_parser.add_argument("--steps", type=int, required=True,
                                  help="число прямоугольников (от 1 до 100000)")
    
    return parser