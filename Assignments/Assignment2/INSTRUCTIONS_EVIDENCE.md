Fixed prompt: "Add a function to calculate late fees for overdue library books."

## Before (file absent)
<paste output; note float usage, missing hints, etc.>

## After (file committed)
<paste output>

## Differences
- ...

Part B: legacy characterisation tests

I haven't seen the class module, so this is a template,  legacy/test_characterisation.py :

import pytest
from legacy_module import some_function  # replace with the real name

@pytest.mark.parametrize("args,expected", [
    ((1, 2), 3),       # replace with values you observed by running the code
])
def test_current_behaviour(args, expected):
    assert some_function(*args) == expected
