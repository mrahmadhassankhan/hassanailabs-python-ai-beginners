# Exercise 5 explained

```python
if message == "":
    reply = "Please type a message."
elif len(message) > 200:
    reply = "Too long: please shorten it."
elif "refund" in message:
    reply = "Routing you to billing."
else:
    reply = "Sending your message to the AI."
```

Python tests the conditions from the top and runs only the first block whose condition is true. That is why the
order matters: a 280-character message that contains "refund" matches both the length test and the refund test, and
the length test wins because it comes first. Real AI apps check cheap things first (empty, too long, blocked words)
so they never pay for a model call they do not need.

Another way to test for an empty message: `if not message:`. An empty string is falsy, so `not message` is True.
