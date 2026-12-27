from main import sum_int

assert sum_int(1, 2) == 3
assert sum_int("1", 1) == "один или оба аргумента НЕ числа"

try:
    sum_int(True, 1)
except ValueError:
    assert True