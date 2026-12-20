# Exercise 11 explained

```python
def run_tool(name, **kwargs):
    if name not in TOOLS:
        return f"Unknown tool: {name}"
    return TOOLS[name](**kwargs)
```

`TOOLS` stores functions as values. `TOOLS[name]` is the function itself (no brackets yet), and `(**kwargs)` calls it,
turning the dictionary of keyword arguments back into `text="a b c"`. Checking `name not in TOOLS` first avoids a
KeyError when a model asks for a tool you do not have, which really happens.

`*counts` collects all positional arguments into a tuple, so `sum(counts)` works for any number of them.

`sorted(..., key=lambda r: r[1], reverse=True)` sorts by what the key function returns: the score. A lambda is a tiny
function written in one expression. `def score(r): return r[1]` and `key=score` would work the same.

Another way for `run_tool`: `tool = TOOLS.get(name)`, then `if tool is None: return ...`.
