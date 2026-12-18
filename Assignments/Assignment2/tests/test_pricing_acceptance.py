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

from decimal import Decimal, ROUND_HALF_UP

TIERS = [(100, Decimal("10")), (500, Decimal("8")), (None, Decimal("6"))]
DISCOUNT_THRESHOLD = Decimal("3000")
DISCOUNT_RATE = Decimal("0.10")

def calculate_price(units: int) -> Decimal:
    if units < 0:
        raise ValueError("units must be non-negative")
    total = Decimal("0")
    lower = 0

    for upper, rate in TIERS:
        if units <= lower:
            break
        top = units if upper is None else min(units, upper)
        total += (top - lower) * rate
        lower = top

    if units >= DISCOUNT_THRESHOLD:
        total -= total * DISCOUNT_RATE

    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)