# Test Plan

This project uses a simple testing approach:
- **Unit tests** for each calculator operation (add/subtract/multiply/divide).
- **Integration-style tests** for a small multi-step calculation flow and reset behavior.

## Unit tests covered
- Addition (includes negatives + decimals)
- Subtraction
- Multiplication with large values
- Division (normal case)
- Division by zero raises an error

## Integration-style tests covered
- Add then multiply (checks methods work together)
- Clear returns zero (reset/clear behavior)

## Regression value
Running `python3 -m pytest` after changes works as regression testing: it quickly detects if something breaks.

## Current status
All tests pass locally using pytest.