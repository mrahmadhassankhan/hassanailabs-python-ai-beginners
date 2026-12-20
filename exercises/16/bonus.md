# Bonus exercise 16: a conversation that forgets old messages

Models can only read a limited number of tokens, so chat apps keep only recent messages. Write a class
`ShortConversation` that INHERITS from your `Conversation` and:

- takes `system_prompt` and `max_messages` in `__init__` (use `super().__init__(system_prompt)`),
- overrides `add` so that, after calling `super().add(role, text)`, it removes the oldest messages while there are
  more than `max_messages`,
- adds a `@property` called `full` that is `True` when the conversation holds exactly `max_messages` messages.

Try it with `max_messages=3` and five messages: only the last three remain. A solution is in `bonus-solution.py`.
