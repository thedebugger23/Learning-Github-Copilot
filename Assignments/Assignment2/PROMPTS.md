## Zero-shot
Prompt: <exact text>
Iterations to pass acceptance tests: <n>
Failures seen: <list>

## Few-shot
Prompt: <exact text, including your 3-4 examples>
Iterations: <n>
Failures seen:

## Chain-of-thought
Prompt: <exact text>
Iterations: <n>
Failures seen:

Zero-shot example prompt:

Write a Python function calculate_price(units: int) -> Decimal. Marginal tiers: first 100 units at 10, next 400 at 8, above 500 at 6. 10% discount if total over 3000. Negative units raise ValueError.

Few-shot adds lines such as  150 units -> 1000 + 400 = 1400.00  and  600 units -> 1000 + 3200 + 600 = 4800, discount -> 4320.00 . Those examples are yours, not from the test file.
