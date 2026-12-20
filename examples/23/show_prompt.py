"""Print the exact prompt that summarise.py sends for the first chunk (no model, no key)."""
from pathlib import Path

from summarise import chunks

first = chunks(Path("article.txt").read_text(encoding="utf-8"))[0]
prompt = (f"Summarise the following text in at most 40 words. "
          f"Keep the key points and add nothing new.\n\nText:\n{first}")
print(prompt[:260], "...")
print(f"\n{len(prompt)} characters, about {len(prompt) // 4} tokens")
