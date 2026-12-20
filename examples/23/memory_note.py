"""Shrink a long chat: summarise the old messages into one note, keep the last two."""
from gemini import generate

history = [
    "You: My name is Sara and I teach maths.", "Bot: Nice to meet you, Sara!",
    "You: I need a quiz on fractions for Monday.", "Bot: Here are five fraction questions.",
    "You: Make them a little easier, please.", "Bot: Done: five easier questions.",
    "You: Thanks. Now a homework sheet.", "Bot: Here is a homework sheet on fractions.",
]
old, recent = history[:-2], history[-2:]
note = generate("Summarise this chat in 2 sentences. Keep names and decisions.\n\nText:\n" + " ".join(old))
print("Note:", note)
print(f"Messages sent next time: 1 note + {len(recent)} recent (instead of {len(history)})")
