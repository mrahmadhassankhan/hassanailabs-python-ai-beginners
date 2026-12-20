# Exercise 16: a Conversation class for an AI chat
# Replace each "raise NotImplementedError". Run: python check.py


class Conversation:
    """The messages of one chat, plus a system prompt that sets the bot's job."""

    def __init__(self, system_prompt):
        """Store system_prompt in self.system_prompt, and start self.messages as an empty list."""
        self.system_prompt = system_prompt
        self.messages = []

    def add(self, role, text):
        """Append the tuple (role, text) to self.messages.
        role must be "user" or "model": otherwise raise ValueError("role must be user or model")."""
        if role not in ("user", "model"):
            raise ValueError("role must be user or model")
        self.messages.append((role, text))

    def last(self, n):
        """Return a list of the last n messages."""
        return self.messages[-n:]

    def as_prompt(self):
        """Return the text: the system prompt on the first line, then one 'role: text' line per message,
        all joined with new lines."""
        lines = [self.system_prompt]
        for role, text in self.messages:
            lines.append(f"{role}: {text}")
        return "\n".join(lines)

    def __len__(self):
        """len(conversation) gives the number of messages."""
        return len(self.messages)

    def __str__(self):
        """str(conversation) gives: Conversation with <n> messages"""
        return f"Conversation with {len(self.messages)} messages"
