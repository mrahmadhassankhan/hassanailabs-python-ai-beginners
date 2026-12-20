# Exercise 22 hints

1. `history.append({"role": role, "parts": [{"text": text}]})` is the whole of `add_message`. No `return` needed.
2. `recent = history[-max_messages:]` makes a new list. Then
   `if recent and recent[0]["role"] == "model": recent = recent[1:]`.
3. In `transcript`, the text of a message is `message["parts"][0]["text"]`. `chat_turn` is four lines: add, ask
   `reply_fn(trim(history, max_messages))`, add the answer, return it.
