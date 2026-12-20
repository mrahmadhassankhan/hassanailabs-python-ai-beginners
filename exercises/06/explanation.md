# Exercise 6 explained

```python
total = 0
for i in range(1, n + 1):
    print(f"Request {i} of {n}")
    total += 100 * i
print(f"Total tokens: {total}")
```

`range(1, n + 1)` counts from 1 up to and including `n`. Each round, `i` is the request number. The f-string prints
the line, and `total += 100 * i` adds this request's tokens to the running total. This is the accumulator pattern:
start at 0 before the loop, add inside the loop, use the result after the loop.

The last `print` is not indented, so it runs once, when the loop is finished.

Another way to count from 1: loop over `range(n)` (0 to n - 1) and use `i + 1` everywhere. It works, but `range(1, n + 1)`
says what you mean.
