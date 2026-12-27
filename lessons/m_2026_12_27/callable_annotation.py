from collections.abc import Callable


def mysum(n1: int, n2: int) -> int:
    return n1 + n2

mysum(1, 2)

def decorator(n1: int, n2: int) -> Callable[[int, str], int]:
    def wrapper(arg1: int, arg2: str):
        return arg1
    return wrapper

wrapper = decorator(1, 2)
# wrapper("1", 1)