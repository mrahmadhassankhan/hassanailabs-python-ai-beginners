# Ask your notes

A terminal assistant that answers questions about your own text notes. It finds the right paragraphs (retrieval),
asks the model to answer from them only, names the source file, and remembers the conversation between runs.

## Project structure

| File | Its job |
|---|---|
| `assistant.py` | The chat loop and `ask()`: retrieval, memory and the model together |
| `retrieval.py` | Splits `notes/*.txt` into chunks and finds the best ones (cosine similarity) |
| `memory.py` | Loads, saves and trims the chat history (`history.json`) |
| `gemini.py` | Calls the Gemini API (or the practice server) |
| `notes/` | Your notes: one `.txt` file per subject, paragraphs separated by a blank line |
| `test_*.py` | The tests, with a fake model: `pytest` runs them with no key |

## Setup

1. Activate the course's virtual environment, then `pip install -r requirements.txt` (in the course folder).
2. Copy `.env.example` to `.env` and paste your Gemini key into it. Never commit `.env`.
   No key yet? Start the practice server (`python ../practice/practice_gemini.py`) in a second terminal and set
   `GEMINI_BASE=http://localhost:8765` and any `GEMINI_API_KEY` in `.env`.

## Use

    python assistant.py

Type a question. `/clear` forgets the conversation, `quit` stops. Add your own `.txt` files to `notes/`.

## Tests

    pytest

## Ideas for next steps

- Embeddings (`embedContent`) instead of word counts, so "holiday" finds "leave".
- A `/add` command that saves a new note.
- Summarise old messages instead of dropping them.
