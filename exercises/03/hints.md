# Exercise 3 hints

1. `len(text)` counts the characters. Two slashes, `//`, divide and drop the part after the point: `57 // 4` is `14`.
2. `%` gives the remainder of a division: `47 % 10` is `7`. Use the variable names (`questions // per_minute`), not the
   numbers, so the code still works when they change.
3. `round(value, 2)` rounds to two decimal places. Multiply first, then round: `round(questions * cost, 2)`.
