# Review: lessons 17 to 20

Answer each question first, then read the answer.

1. What is `[n * n for n in range(4)]`?
   **Answer:** `[0, 1, 4, 9]`.
2. What does `yield` do in a function?
   **Answer:** it hands out one value and pauses the function there, which makes the function a generator.
3. What is `Counter("banana").most_common(1)`?
   **Answer:** `[('a', 3)]`: the letter a appears three times.
4. Which function checks that a WHOLE string matches a pattern?
   **Answer:** `re.fullmatch`. `re.search` finds a match anywhere, and `re.match` only at the start.
5. What do the status codes 404 and 429 mean?
   **Answer:** 404: not found. 429: too many requests, so wait and try again.
