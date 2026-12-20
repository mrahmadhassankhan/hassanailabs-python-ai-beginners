# Exercise 14 hints

1. `safe_int`: put `return int(text)` inside `try:`, and `return default` inside `except ValueError:`.
2. `check_temperature`: `if not 0 <= value <= 2:` then `raise ValueError("temperature must be between 0 and 2")`.
   After the if, `return value`.
3. `ask_with_retry`: loop `for attempt in range(tries):`, and inside it `try: return call()` with
   `except RateLimitError: pass`. A `return` inside the loop ends the function at once. After the loop, return the
   "Service busy" text.
