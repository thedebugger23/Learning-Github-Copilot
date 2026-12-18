NEGATIVE_AMOUNT_RESULT = -1
SURCHARGE_THRESHOLD = 1000
SURCHARGE_AMOUNT = 10
VIP_DISCOUNT = 5
ROUNDING_PLACES = 2
VIP_CUSTOMER_TYPE = "vip"
SURCHARGED_PLANS = {"std", "pre"}
PLAN_RATES = {
    "std": 0.1,
    "pre": 0.15,
    "emp": 0.03,
}


def _is_negative_amount(amount: int | float) -> bool:
    return amount < 0


def _apply_surcharge(amount: int | float, fee: float) -> float:
    if amount > SURCHARGE_THRESHOLD:
        return fee + SURCHARGE_AMOUNT
    return fee


def calculate_fee(
    plan: str,
    amount: int | float,
    customer_type: str | None = None,
) -> float | int | None:
    if _is_negative_amount(amount):
        return NEGATIVE_AMOUNT_RESULT
    if plan not in PLAN_RATES:
        return None

    fee = amount * PLAN_RATES[plan]
    if plan in SURCHARGED_PLANS:
        fee = _apply_surcharge(amount, fee)
    if plan == "pre" and customer_type == VIP_CUSTOMER_TYPE:
        fee -= VIP_DISCOUNT
    return round(fee, ROUNDING_PLACES)


def fmt(value: int | float | None) -> str:
    if value is None:
        return "N/A"
    elif value == NEGATIVE_AMOUNT_RESULT:
        return "ERR"
    else:
        return "Rs." + str(value)
