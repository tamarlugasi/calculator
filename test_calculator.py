import pytest

from calculator import add, divide, mul, substract


def test_add():
    assert add(3, 5) == 8

def test_divide():
    assert divide(6, 3) == 2.0

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(4,0)

def test_mul():
    assert mul(3, 5) == 15

def test_substract():
    assert substract(8,5) == 3