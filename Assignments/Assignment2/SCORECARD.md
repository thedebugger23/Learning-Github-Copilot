| Criterion (1-5)                     | Zero-shot | Few-shot | CoT |
|-------------------------------------|-----------|----------|-----|
| Correctness (first-attempt passes)  |           |          |     |
| Readability                         |           |          |     |
| Convention compliance               |           |          |     |
| Edge-case coverage                  |           |          |     |
| Iterations needed                   |           |          |     |

Rubric: 5 = all tests pass first time / clear names and small functions / type hints, Decimal, docstrings / handles all boundaries. 1 = fails most.

## Recommendation
Default to <technique> for this class of task because <evidence from the table>.

 .github/copilot-instructions.md 

# Coding conventions
- Python 3.10+, type hints on every function, one-line docstrings.
- Use Decimal for money, never float. Round with ROUND_HALF_UP.
- Raise ValueError for invalid input. Never use bare except.
- snake_case names, functions under 20 lines, constants in UPPER_CASE.
- Every new function needs a pytest test in tests/.