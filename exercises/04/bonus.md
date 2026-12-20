# Bonus exercise 4: a token usage report

Ask the user for three numbers: the tokens used by three AI requests. Then print a neat table, with the names on the
left and the numbers on the right, plus a total, like this (for 1200, 45000 and 830):

```
Request      Tokens
first         1,200
second       45,000
third           830
-------------------
total        47,030
```

Use `:<` and `:>` with a width, and `,` for thousands. A solution is in `bonus-solution.py`.
