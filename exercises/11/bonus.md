# Bonus exercise 11: count the messages in a conversation tree

In some chat apps, every message can have replies, and every reply can have replies:

```python
thread = {"text": "What is Python?", "replies": [
    {"text": "A language.", "replies": [
        {"text": "Which kind?", "replies": []},
    ]},
    {"text": "It is used for AI.", "replies": []},
]}
```

Write a RECURSIVE function `count_messages(message)` that returns how many messages are in the tree (here 4): one for
the message itself, plus `count_messages` of each reply. Then write `deepest(message)` that returns how many levels
deep the tree goes (here 3). What is the base case in each function? A solution is in `bonus-solution.py`.
