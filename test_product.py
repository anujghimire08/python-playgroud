import pytest

from product import calculate_total

def test_calculate_total():
    assert calculate_total(4700, 2) == 9400

def test_zero_quantity():
    assert calculate_total(4700, 0) == 0

def test_single_quantity():
    assert calculate_total(4700, 1) == 4700


def test_negative_price():
    with pytest.raises(ValueError):
        calculate_total(-100, 2)

def test_negative_quantity():
    with pytest.raises(ValueError):
        calculate_total(4700, -1)    