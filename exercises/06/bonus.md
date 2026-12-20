# Bonus exercise 6: a number pyramid

Ask for a height and print a centred number pyramid with nested loops. For height 4:

```
   1
  121
 12321
1234321
```

Each row has spaces, then numbers going up to the row number, then back down. Use one loop for the rows, and inner
loops (or `range` with a negative step) for the numbers. Print pieces with `end=""` and finish each row with `print()`.
A solution is in `bonus-solution.py`.
