from decimal import Decimal


def calculate_price(units: int) -> Decimal:
    if units < 0:
        raise ValueError("units must be non-negative")

    total = Decimal("0")
    first_tier = min(units, 100)
    total += first_tier * Decimal("10")

    second_tier = min(max(units - 100, 0), 400)
    total += second_tier * Decimal("8")

    remaining_units = max(units - 500, 0)
    total += remaining_units * Decimal("6")

    if total > Decimal("3000"):
        total *= Decimal("0.90")

    return total.quantize(Decimal("0.01"))
