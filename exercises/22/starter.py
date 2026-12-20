# Exercise 22: the memory of a chatbot
# Messages use Gemini's shape: {"role": "user" or "model", "parts": [{"text": "..."}]}
# Replace each "raise NotImplementedError". Run: python check.py


def add_message(history, role, text):
    """Append one message in Gemini's shape to the list history (change the list, return nothing)."""
    raise NotImplementedError


def trim(history, max_messages):
    """Return a NEW list with at most the last max_messages messages.
    If that list starts with a "model" message, drop it, so it always starts with "user"."""
    raise NotImplementedError


def transcript(history):
    """Return the chat as text, one line per message: "You: <text>" for user and "Bot: <text>" for model."""
    raise NotImplementedError


def chat_turn(history, text, reply_fn, max_messages=21):
    """One turn of the chat: add the user's text, call reply_fn(trim(history, max_messages)) to get the answer,
    add the answer as a "model" message, and return the answer."""
    raise NotImplementedError
