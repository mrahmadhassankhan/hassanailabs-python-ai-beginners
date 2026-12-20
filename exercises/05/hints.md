# Exercise 5 hints

1. Start with `if message == "":` and put `reply = "Please type a message."` on the next line, indented by 4 spaces.
2. The next two tests use `elif`: `elif len(message) > 200:` and `elif "refund" in message:`. Every `if`, `elif` and
   `else` line ends with a colon.
3. The last case is `else:` with no condition. Delete the old `reply = "____"` line, and keep `print(reply)` at the
   left edge, not indented, so it runs in every case.
