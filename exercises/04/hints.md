# Exercise 4 hints

1. `input("Topic? ")` shows the question, waits for the answer, and gives it back as a string: `topic = input("Topic? ")`.
2. `input` always gives text. Wrap it in `int()` to get a number: `words = int(input("How many words? "))`.
3. Print with f-strings: `print(f"Explain {topic} in {words} words.")` and `print(f"With a margin: {words + 10}")`.
