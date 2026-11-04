import sys
import math
from calc import equations as eq

MAX_VALUE = 50000


def print_help():
    print("mathtool — решение уравнений вида A*x^2 + B*x + C = 0")
    print()
    print("Использование:")
    print("    python mathtool.py                         вывод справки")
    print("    python mathtool.py --help                  вывод справки")
    print("    python mathtool.py solve                   ввод коэффициентов с клавиатуры")
    print("    python mathtool.py solve -a 1 -b -3 -c 2   решение с заданными коэффициентами")
    print()
    print(f"Коэффициенты A, B, C — целые числа, по модулю не превышающие {MAX_VALUE}.")


def parse_arguments(args):
    if len(args) == 0 or args[0] == "--help":
        print_help()
        sys.exit(0)

    if args[0] != "solve":
        print("ОШИБКА: неизвестная команда", file=sys.stderr)
        sys.exit(1)

    if len(args) == 1:
        
        a_str = input("Введите A: ")
        b_str = input("Введите B: ")
        c_str = input("Введите C: ")
    elif len(args) == 7:
        # "solve -a .. -b .. -c .."
        if args[1] != "-a" or args[3] != "-b" or args[5] != "-c":
            print("ОШИБКА: неизвестный параметр", file=sys.stderr)
            sys.exit(1)
        a_str, b_str, c_str = args[2], args[4], args[6]
    else:
        print("ОШИБКА: неверный набор параметров", file=sys.stderr)
        sys.exit(1)

    return a_str, b_str, c_str


def convert_to_int(a_str, b_str, c_str):
    try:
        a = int(a_str)
        b = int(b_str)
        c = int(c_str)
    except ValueError:
        print("ОШИБКА: коэффициент не является целым числом", file=sys.stderr)
        sys.exit(1)
    return a, b, c

def main():
    a_str, b_str, c_str = parse_arguments(sys.argv[1:])
    a, b, c = convert_to_int(a_str, b_str, c_str)
    eq.solve(a, b, c, MAX_VALUE)
    sys.exit(0)

if __name__ == "__main__":
    main()