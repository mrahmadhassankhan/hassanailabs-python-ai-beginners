# Exercise 2 explained

`bot_name = "StudyBot"` stores a string (text). `max_words = 40` stores an int (a whole number). The check looks at
the type too: `"40"` in quotes would be text, not a number.

The f-string puts the values into the text where the curly brackets are:

```python
prompt = f"You are {bot_name}. Answer in at most {max_words} words."
```

`{max_words}` is a number, and the f-string turns it into text for you. That is why f-strings are the easiest way
to build prompts: you write the sentence once and change the variables.

Another way, without an f-string, is to join pieces with `+`. Then you must turn the number into text with `str()`:

```python
prompt = "You are " + bot_name + ". Answer in at most " + str(max_words) + " words."
```

It works, but it is longer and easy to get wrong (a missing space, or a TypeError if you forget `str`).
