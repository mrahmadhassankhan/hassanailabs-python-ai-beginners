# Bonus 27: add_note for an /add command, with a demo in a temporary folder (no key needed).
import tempfile
from pathlib import Path


def add_note(text, folder):
    """Append text as a new paragraph to inbox.txt in folder."""
    path = Path(folder) / "inbox.txt"
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    path.write_text((old.rstrip("\n") + "\n\n" if old else "") + text.strip() + "\n", encoding="utf-8")


# In assistant.py's loop:
#     if question.startswith("/add "):
#         add_note(question[5:], "notes")
#         chunks = load_chunks()
#         print("Saved.")
#         continue

with tempfile.TemporaryDirectory() as folder:
    add_note("The office is closed on public holidays.", folder)
    add_note("Lunch is at 1 pm.", folder)
    print((Path(folder) / "inbox.txt").read_text(encoding="utf-8"))
