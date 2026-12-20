# Exercise 22 explained

A model remembers nothing between requests. A chatbot "remembers" because YOUR program keeps the history and sends
it again with every question. That is all `chat_turn` does:

```python
add_message(history, "user", text)
answer = reply_fn(trim(history, max_messages))
add_message(history, "model", answer)
return answer
```

`trim` exists because every model has a context window, a limit on how much text it can read at once, and because
you pay for every token you send, every turn. Keeping only the recent messages keeps requests small. It drops a
leading "model" message so the conversation always starts with the user, as chat APIs expect.

`reply_fn` is a function passed in: in the check it is a fake model, in `examples/22/chat.py` it is the real
`generate()`. Passing the model in as a function makes the chat logic easy to test without a key (lesson 26).
