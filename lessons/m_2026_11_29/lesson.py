def factorial(n):  # 4! = 1 ⋅ 2 ⋅ 3 ⋅ 4 = 24
    
    # базовый случай
    if n == 0:
        return 1

    # Рекурсивный случай
    result = n * factorial(n - 1)

    return result


factorial(4)


def nested_sum(values):
    total = 0
    for value in values:
        if isinstance(value, list):
            total += nested_sum(value)
        else:
            total += value
    return total

assert nested_sum([1, [2, [3]], []]) == 6
assert nested_sum([1, [2, [3]], [1, 2]]) == 9
