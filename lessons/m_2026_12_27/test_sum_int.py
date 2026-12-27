from main import sum_int
import pytest


"""
@pytest.mark.parametrize("test_input,expected", [("3+5", 8), ("2+4", 6), ("6*9", 42)])
def test_eval(test_input, expected):
    assert eval(test_input) == expected
"""

@pytest.mark.parametrize(
    "number1, number2, expected",
    [
        (1, 2, 3),
        (["1"], 1, "один или оба аргумента НЕ числа"),
        (1, 5, 6),
    ]
)
def test_sum_int(number1, number2, expected):
    assert sum_int(number1, number2) == expected


@pytest.mark.parametrize(
    "number1, number2, expected_error",
    [
        (True, 2, ValueError),
        (2, True, ValueError),
        (True, True, ValueError),
        ("True", 2, TypeError),
        (2, "True", TypeError),
        ("True", "True", TypeError),
    ]
)
def test_sum_int_errors(number1, number2, expected_error):
    with pytest.raises(expected_error):
        sum_int(number1, number2)