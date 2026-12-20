# Exercise 14 explained

```python
def safe_int(text, default=0):
    try:
        return int(text)
    except ValueError:
        return default
```

The code that might fail goes in `try`. If `int` raises a ValueError, Python jumps to the matching `except` block.
Catch only the error you expect: a bare `except:` would also hide real bugs.

`check_temperature` does the opposite: it RAISES an error. When a value is impossible, raising is better than
returning something odd, because the caller cannot miss it.

```python
def ask_with_retry(call, tries=3):
    for attempt in range(tries):
        try:
            return call()
        except RateLimitError:
            pass
    return "Service busy, please try later."
```

`return call()` leaves the function as soon as one call works. A RateLimitError is caught, `pass` does nothing, and the
loop tries again. Only when every try failed does the code after the loop run. Real apps also wait between tries
(`time.sleep`), longer each time, as in the lesson. The check leaves that out so it runs fast.
