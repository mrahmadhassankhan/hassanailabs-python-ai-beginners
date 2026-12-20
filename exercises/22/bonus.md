# Bonus exercise 22: chat commands

Add three commands to the chatbot from `examples/22/chat.py` (or to a copy that uses a practice reply function):

- `/tokens` prints an estimate of the tokens in the whole history (characters divided by 4),
- `/undo` removes the last question and its answer,
- `/history` prints the transcript.

Commands start with `/` and are never sent to the model. The solution uses a tiny practice reply function, so it
runs with no key. A solution is in `bonus-solution.py`.
