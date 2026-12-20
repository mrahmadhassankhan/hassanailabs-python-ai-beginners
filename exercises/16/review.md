# Review: lessons 13 to 16

Answer each question first, then read the answer.

1. Which mode of `open()` adds to the end of a file instead of replacing it?
   **Answer:** `"a"`, append. `"w"` replaces the file, and no mode (or `"r"`) reads it.
2. What is the difference between `json.loads` and `json.load`?
   **Answer:** `json.loads` reads JSON from a string; `json.load` reads it from an open file. (The s means string.)
3. Which block runs whether an exception happened or not?
   **Answer:** `finally`. `else` runs only when no exception happened.
4. In a traceback, which line do you read first?
   **Answer:** the last one: it names the exception and its message. The lines above show where it happened.
5. What is `self` in a method?
   **Answer:** the object the method was called on. In `bot.ask("Hi")`, `self` is `bot`.
