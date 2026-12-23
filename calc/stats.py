import math

MAX_COUNT = 20
MAX_ABS = 10000

def read_numbers(path):
    if path is not None:
        with open(path, encoding="utf-8-sig") as source:
            text = source.read()
    else:
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if line.strip() == "":
                break
            if line.strip().lower() == "exit":
                return None
            lines.append(line)
        text = "\n".join(lines)
    

    numbers = []
    for word in text.split():
        try:
            value = float(word)
        except ValueError:
            raise ValueError(f"{word} не является числом")
        
        # проверяем конечность
        if not math.isfinite(value):
            raise ValueError(f"{word} не является конечным числом")
        
        # проверяем диапазон
        if abs(value) > MAX_ABS:
            raise ValueError(f"значение {value} вне допустимого диапазона")
        
        numbers.append(value)
    
    # проверяем количество
    if len(numbers) == 0:
        raise ValueError("последовательность пуста")
    if len(numbers) > MAX_COUNT:
        raise ValueError(f"слишком много чисел: {len(numbers)} (максимум {MAX_COUNT})")
    
    return numbers


def count(values):
    return len(values)

def total(values):
    result = 0
    for v in values:
        result += v
    return result

def mean(values):
    return total(values) / len(values)

def sum_of_squares(values):
    result = 0
    for v in values:
        result += v ** 2
    return result

def rms(values):
    return math.sqrt(sum_of_squares(values) / len(values))

def sum_of_squared_deviations(values):
    m = mean(values)
    result = 0
    for v in values:
        result += (v - m) ** 2
    return result

def variance(values): #Дисперсия по N
    return sum_of_squared_deviations(values) / len(values)

def std_dev(values):
    return math.sqrt(variance(values))

def sample_std_dev(values):
    if len(values) < 2:
        return None
    return math.sqrt(sum_of_squared_deviations(values) / (len(values) - 1))

def minimum(values):
    result = values[0]
    for v in values:
        if v < result:
            result = v
    return result

def maximum(values):
    result = values[0]
    for v in values:
        if v > result:
            result = v
    return result

def positive_count(values):
    result = 0
    for v in values:
        if v > 0:
            result += 1
    return result

def negative_count(values):
    result = 0
    for v in values:
        if v < 0:
            result += 1
    return result


REPORT = [
    ("Количество", count, "d"),
    ("Сумма", total, ".3f"),
    ("Ср. арифм.", mean, ".3f"),
    ("Сумма кв.", sum_of_squares, ".3f"),
    ("Ср. кв.", rms, ".3f"),
    ("Дисперсия", variance, ".3f"),
    ("СКО", std_dev, ".3f"),
    ("Станд. откл.", sample_std_dev, ".3f"),
    ("Наименьшее", minimum, ".3f"),
    ("Наибольшее", maximum, ".3f"),
    ("Положительных", positive_count, "d"),
    ("Отрицательных", negative_count, "d"),]