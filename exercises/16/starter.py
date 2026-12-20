# Exercise 16: a Conversation class for an AI chat
# Replace each "raise NotImplementedError". Run: python check.py


class Conversation:
    """The messages of one chat, plus a system prompt that sets the bot's job."""

    def __init__(self, system_prompt):
        """Store system_prompt in self.system_prompt, and start self.messages as an empty list."""
        raise NotImplementedError

    def add(self, role, text):
        """Append the tuple (role, text) to self.messages.
        role must be "user" or "model": otherwise raise ValueError("role must be user or model")."""
        raise NotImplementedError

    def last(self, n):
        """Return a list of the last n messages."""
        raise NotImplementedError

    def as_prompt(self):
        """Return the text: the system prompt on the first line, then one 'role: text' line per message,
        all joined with new lines."""
        raise NotImplementedError

    def __len__(self):
        """len(conversation) gives the number of messages."""
        raise NotImplementedError

    def __str__(self):
        """str(conversation) gives: Conversation with <n> messages"""
        raise NotImplementedError
