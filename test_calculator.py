import pytest
from calculator import Calculator

calc = Calculator()

@pytest.mark.parametrize("a,b,expected", [
    (5, 3, 8),
    (-5, 2, -3),
    (2.5, 1.5, 4.0),
])
def test_add(a, b, expected):
    assert calc.add(a, b) == expected

def test_subtract():
    assert calc.subtract(10, 4) == 6

def test_multiply_large():
    assert calc.multiply(1_000_000, 5) == 5_000_000

def test_divide_normal():
    assert calc.divide(9, 3) == 3

def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        calc.divide(10, 0)

# Integration-style checks (simple flow)
def test_flow_add_then_multiply():
    step1 = calc.add(2, 3)          # 5
    step2 = calc.multiply(step1, 4) # 20
    assert step2 == 20

def test_clear_resets_to_zero():
    assert calc.clear() == 0