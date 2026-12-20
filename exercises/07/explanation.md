# Exercise 7 explained

```python
clean = message.strip().lower()
is_question = clean.endswith("?")
no_punct = clean.replace("!", "").replace("?", "").replace(",", "")
words = no_punct.split()
first_word = words[0]
last_word = words[-1]
```

Strings never change: every method returns a NEW string, and you keep it by assigning it to a name. That is why each
step stores its result. Chaining (`.strip().lower()`) works because each method returns a string, and the next method
is called on that new string.

`is_question` is checked on `clean`, before the question mark is removed. Order matters.

Another way to remove punctuation is a loop, as in the lesson's tokenizer:

```python
no_punct = clean
for mark in "!?,":
    no_punct = no_punct.replace(mark, "")
```

This is shorter when there are many characters to remove.
