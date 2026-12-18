# Tiered pricing rules
- Input: whole number of units. Output: Decimal rounded to 2 places.
- Marginal tiers: units 1-100 at 10, 101-500 at 8, above 500 at 6.
- 0 units costs 0.00. Negative units raise ValueError.
- If the tier total is greater than 3000, apply a 10% discount.
- Discount is applied to the total, and round half up to 2 places.