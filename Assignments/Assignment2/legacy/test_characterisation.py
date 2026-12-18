import pytest

from legacy_module import calculate_fee, fmt


@pytest.mark.parametrize(
    ("plan", "amount", "customer", "expected"),
    [
        ("std", 0, None, 0.0),
        ("std", 1000, None, 100.0),
        ("std", 1001, None, 110.1),
        ("pre", 0, None, 0.0),
        ("pre", 1000, None, 150.0),
        ("pre", 1001, None, 160.15),
        ("emp", 0, None, 0.0),
        ("emp", 1000, None, 30.0),
        ("emp", 1001, None, 30.03),
        ("pre", 100, "vip", 10.0),
        ("pre", 1001, "vip", 155.15),
        ("std", -1, None, -1),
        ("pre", -1, None, -1),
        ("emp", -1, None, -1),
        ("unknown", 100, None, None),
    ],
)
def test_calculate_fee_characterisation(plan, amount, customer, expected):
    assert calculate_fee(plan, amount, customer) == expected


def test_calculate_fee_none_amount_raises_type_error():
    with pytest.raises(TypeError):
        calculate_fee("std", None)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, "N/A"),
        (-1, "ERR"),
        (0, "Rs.0"),
        (10.5, "Rs.10.5"),
    ],
)
def test_fmt_characterisation(value, expected):
    assert fmt(value) == expected
