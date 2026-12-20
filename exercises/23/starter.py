# Exercise 23: a summariser that works on any length of text
# The model is passed in as a function: model_fn(prompt) returns the answer text.
# Replace each "raise NotImplementedError". Run: python check.py


def estimate_tokens(text):
    """Return a rough token count: one token is about 4 characters of English. Use whole numbers (//)."""
    raise NotImplementedError


def chunks(text, size):
    """Split text at blank lines ("\n\n") into pieces of at most about size characters.
    Add paragraphs to the current piece; when the next one would pass size, start a new piece.
    Strip each piece, and never return an empty piece."""
    raise NotImplementedError


def summary_prompt(text, words):
    """Return the prompt: f"Summarise the following text in at most {words} words. " +
    "Keep the key points and add nothing new.\n\nText:\n" + text"""
    raise NotImplementedError


def summarise_long(text, words, model_fn, size=1200):
    """Summarise each chunk with model_fn(summary_prompt(chunk, words)).
    One chunk: return its summary. More: join the summaries with "\n" and summarise that (the summary of summaries)."""
    raise NotImplementedError
