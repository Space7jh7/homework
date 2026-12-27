
def sum_int(n1: int, n2: int) -> int | str:

    if type(n1) == bool or type(n2) == bool:
        raise ValueError("Одно из значений имеет тип bool")

    if type(n1) == str or type(n2) == str:
        raise TypeError("Одно из значений имеет тип str")

    if type(n1) != int or  type(n2) != int:
        return "один или оба аргумента НЕ числа"

    return n1 + n2