# Exercise 15 explained

The three bugs, and how to spot each:

1. `"\n".join(lines[1:])` skips index 0, the first message. Printing `lines` shows it is there, so the bug must be in
   the return line. Fix: `"\n".join(lines)`.
2. `total = count` replaces the total each time, so only the last count survives (30). This is a logic error: no
   crash, just a wrong answer. Stepping through the loop with `n` and `p total` shows 10, then 20, then 30. Fix:
   `total += count`.
3. `history[-n:-1]` stops BEFORE the last item, because a slice never includes its stop. Fix: `history[-n:]`,
   which goes to the end.

The method matters more than the fixes: compare what the code does with what it should do, look at the values in
the middle (print, `breakpoint()`, or the VS Code debugger), and narrow the problem down until one line is left.
