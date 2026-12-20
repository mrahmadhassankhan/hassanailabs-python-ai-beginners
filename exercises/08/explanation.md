# Exercise 8 explained

```python
history.append(("user", "Thanks!"))

user_count = 0
for role, text in history:
    if role == "user":
        user_count += 1

recent = history[-3:]

lines = []
for role, text in history:
    lines.append(f"{role}: {text}")
```

`append` changes the list in place, so the new message is the last item. The loops unpack each tuple into `role` and
`text`. Counting is the accumulator pattern from lesson 6. `history[-3:]` starts three from the end and goes to the
end, so it works however long the history gets.

This is exactly how AI chat apps keep a conversation: a list of messages, each with a role. In lesson 22 you send such
a list to a real model and keep only the recent part when it gets long.

Another way for the count, once you know comprehensions (lesson 17):
`user_count = sum(1 for role, text in history if role == "user")`.
