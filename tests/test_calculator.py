import pytest

from core.calculator import Calculator


def test_div_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        Calculator().div(4, 0)


@pytest.mark.parametrize(
    "op, a, b, expected",
    [
        ("add", 4.1, 5.9, 10.0),
        ("add", -1.0, -1.0, -2.0),
        ("mul", -1.0, 1.0, -1.0),
        ("mul", 0.0, -1.0, 0.0),
    ],
)
def test_add_and_mul(op, a, b, expected):
    calc = Calculator()
    method = getattr(calc, op)
    assert method(a, b) == expected

