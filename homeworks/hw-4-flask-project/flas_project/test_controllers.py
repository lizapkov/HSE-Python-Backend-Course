import pytest
from controllers import operation, multiply, divide


@pytest.mark.parametrize('a, b, expected', [(1, 2, 3), (5, -4, 1), (7, 8, 15), (8, 9, 17)])

def test_operation(a: int, b: int, expected: int) -> None:
    received = operation(a, b)
    assert received == expected


@pytest.mark.parametrize('a, b, expected', [(1, 2, 2), (5, -4, -20), (7, 8, 56), (8, 9, 72)])

def test_multiplication(a: int, b: int, expected: int) -> None:
    received = multiply(a, b)
    assert received == expected

@pytest.mark.parametrize('a, b, expected', [(4, 2, 2), (5, -5, -1), (24, 8, 3), (90, 9, 10)])

def test_division(a: float, b: float, expected: float) -> None:
    received = divide(a, b)
    assert received == expected
