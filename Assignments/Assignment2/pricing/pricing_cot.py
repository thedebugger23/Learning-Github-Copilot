from decimal import Decimal


def _validate_units(units: int) -> None:
    if units < 0:
        raise ValueError("units must be non-negative")


def _split_units(units: int) -> tuple[int, int, int]:
    first_tier = min(units, 100)
    second_tier = min(max(units - 100, 0), 400)
    third_tier = max(units - 500, 0)
    return first_tier, second_tier, third_tier


def _calculate_tier_cost(units: int, rate: Decimal) -> Decimal:
    return Decimal(units) * rate


def _sum_tier_costs(tier_units: tuple[int, int, int]) -> Decimal:
    rates = (Decimal("10"), Decimal("8"), Decimal("6"))
    return sum(
        (_calculate_tier_cost(units, rate) for units, rate in zip(tier_units, rates)),
        Decimal("0"),
    )


def _apply_discount(total: Decimal) -> Decimal:
    if total > Decimal("3000"):
        return total * Decimal("0.90")
    return total


def _round_price(total: Decimal) -> Decimal:
    return total.quantize(Decimal("0.01"))


def calculate_price(units: int) -> Decimal:
    _validate_units(units)
    tier_units = _split_units(units)
    total = _sum_tier_costs(tier_units)
    discounted_total = _apply_discount(total)
    return _round_price(discounted_total)
