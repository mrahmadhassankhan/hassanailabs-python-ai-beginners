# Exercise 4 explained

```python
topic = input("Topic? ")
words = int(input("How many words? "))
print(f"Explain {topic} in {words} words.")
print(f"With a margin: {words + 10}")
```

`input()` shows its text, waits until you press Enter, and returns what you typed as a string. The topic can stay
text. The word count must be a number, because line 4 adds 10 to it: `"30" + 10` would be a TypeError, and with text
you would only be able to join, not add. So `int(...)` wraps the `input(...)`.

The last check types different answers ("Python" and "5"). It passes only when your code uses the variables, which
is the whole point of asking.

Another way: keep the text and convert later:

```python
words_text = input("How many words? ")
words = int(words_text)
```

Two lines are easier to read for some people, and both are fine.
