# Exercise 6 hints

1. `range(1, n + 1)` gives 1, 2, ..., n. The stop number is never included, so you need `n + 1`.
2. Before the loop: `total = 0`. Inside the loop (indented): print the line, then `total += 100 * i`.
3. After the loop (not indented): `print(f"Total tokens: {total}")`. If it is indented, it prints on every round.
