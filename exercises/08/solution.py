# Exercise 8: work with a chat history
# Each message is a tuple: (role, text). Run: python check.py

history = [
    ("user", "Hi!"),
    ("model", "Hello! How can I help?"),
    ("user", "What is a list?"),
    ("model", "An ordered collection of values."),
]

# 1. Add the user's next message to the end: ("user", "Thanks!")
history.append(("user", "Thanks!"))

# 2. user_count: how many messages have the role "user" (loop and count)
user_count = 0
for role, text in history:
    if role == "user":
        user_count += 1

# 3. recent: a list of the LAST 3 messages (use a slice)
recent = history[-3:]

# 4. lines: a list of strings like "user: Hi!", one per message, in order
lines = []
for role, text in history:
    lines.append(f"{role}: {text}")
