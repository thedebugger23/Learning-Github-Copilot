import importlib
from decimal import Decimal

import pytest

MODULES = ["pricing_zero_shot", "pricing_few_shot", "pricing_cot"]

CASES = [
    (0, "0.00"),
    (1, "10.00"),
    (100, "1000.00"),
    (101, "1008.00"),
    (350, "3000.00"),      # exactly 3000: no discount
    (351, "2707.20"),      # 3008 * 0.9
    (500, "3780.00"),      # 4200 * 0.9
    (501, "3785.40"),      # 4206 * 0.9
    (1000, "6480.00"),     # 7200 * 0.9
]

@pytest.fixture(params=MODULES)
def calc(request):
    return importlib.import_module(request.param).calculate_price

def test_negative_units_rejected(calc):
    with pytest.raises(ValueError):
        calc(-1)


def test_returns_decimal(calc):
    assert isinstance(calc(10), Decimal)

@pytest.mark.parametrize("units,expected", CASES)
def test_price(calc, units, expected):
    assert calc(units) == Decimal(expected)