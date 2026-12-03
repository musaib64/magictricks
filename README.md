
# Math Magic Tricks

A Python package containing simple mathematical tricks and puzzles.

## Installation

```bash
pip install math-magic-tricks
```

## Example

```python
from math_magic_tricks import birth_year_trick

result = birth_year_trick(14, 1998)
print(result)
```

Output:

```text
1428
```

## How it works

The trick calculates:

(number × 2 + 5) × 50 + (target year − 250) − birth year

With the default target year of 2026, this simplifies to:

100 × number + 2026 − birth year

## License

MIT
