from calculator import add, divide, mul


def test_add():
    assert add(3, 5) == 8

def test_divide():
    assert divide(6, 3) == 2.0

def test_divide_by_zero():
    assert divide(4, 0) == "you cant divide with 0"

def test_mul():
    assert mul(3, 5) == 15