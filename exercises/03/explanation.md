# Exercise 3 explained

```python
chars = len(text)                     # 56 characters
tokens = chars // 4                   # 14: about 4 characters per token, rounded down
minutes = questions // per_minute     # 4 full minutes of 10 requests
left_over = questions % per_minute    # 7 questions left for the fifth minute
total = round(questions * cost, 2)    # 7.05
```

`//` is floor division: it divides and throws the remainder away, so `tokens` is an int. `%` is the remainder.
Together they answer "how many full groups, and how many are left", which comes up all the time: pages of results,
batches of requests, minutes and seconds.

Why `round`? Floats are stored in binary, so some results come out like `7.050000000000001`. Rounding keeps the
printed money tidy. For real money, the `decimal` module (shown in the lesson) is exact.

Another way for the minutes: `minutes, left_over = divmod(questions, per_minute)` does both in one line.
