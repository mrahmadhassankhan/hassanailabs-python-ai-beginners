# Bonus exercise 27: an /add command

Give the capstone in `examples/27` a way to learn: a command `/add <text>` that saves a new note.

1. Write `add_note(text, folder)` that appends the text as a new paragraph to `inbox.txt` in the notes folder
   (a blank line before it), creating the file if it is missing.
2. In `assistant.py`, when the input starts with `/add `, call it, reload the chunks, and print "Saved.".
3. Write a test for `add_note` with `tmp_path`.

A solution is in `bonus-solution.py`: `add_note` with a small demo in a temporary folder. It runs with no key.
