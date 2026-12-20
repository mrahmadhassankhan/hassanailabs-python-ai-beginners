# Exercise 10 explained

```python
def build_prompt(question, max_words=50):
    return f"Answer in at most {max_words} words: {question}"

def estimate_tokens(text):
    return len(text) // 4

def fits(text, limit):
    return estimate_tokens(text) <= limit
```

Each function takes its inputs as parameters and gives one result back with `return`. Nothing is printed inside
them, so the caller decides what to do with the result: print it, store it, or pass it to another function.

`fits` reuses `estimate_tokens` instead of repeating `len(text) // 4`. If you later improve the estimate, `fits`
improves too. That is the point of functions: write a rule once, use it everywhere.

`fits` could also be written with an if:

```python
def fits(text, limit):
    if estimate_tokens(text) <= limit:
        return True
    return False
```

It works, but the comparison already gives True or False, so the one-line version is clearer.

The `if __name__ == "__main__":` block at the bottom runs only when you run the file yourself, not when the check
imports it. You learn why in lesson 12.
