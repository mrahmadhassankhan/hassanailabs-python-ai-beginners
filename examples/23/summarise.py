"""Summarise a long text file:  python summarise.py article.txt --words 60"""
import argparse
from pathlib import Path

from gemini import generate

CHUNK_CHARS = 1200          # about 300 tokens (a token is about 4 characters of English)


def chunks(text, size=CHUNK_CHARS):
    """Split text into pieces of at most about size characters, at paragraph breaks."""
    pieces, current = [], ""
    for paragraph in text.split("\n\n"):
        if current and len(current) + len(paragraph) > size:
            pieces.append(current.strip())
            current = ""
        current += paragraph + "\n\n"
    if current.strip():
        pieces.append(current.strip())
    return pieces


def summarise(text, words):
    prompt = (f"Summarise the following text in at most {words} words. "
              f"Keep the key points and add nothing new.\n\nText:\n{text}")
    return generate(prompt, temperature=0.2)


def main():
    parser = argparse.ArgumentParser(description="Summarise a long text file.")
    parser.add_argument("file", help="the text file to summarise")
    parser.add_argument("--words", type=int, default=80, help="the longest summary you want")
    args = parser.parse_args()

    text = Path(args.file).read_text(encoding="utf-8")
    parts = chunks(text)
    print(f"{len(text)} characters, about {len(text) // 4} tokens, {len(parts)} chunks")
    partial = [summarise(part, args.words) for part in parts]
    for number, summary in enumerate(partial, start=1):
        print(f"Chunk {number}: {summary}")
    final = summarise("\n".join(partial), args.words) if len(partial) > 1 else partial[0]
    print("\nSummary of summaries:", final)


if __name__ == "__main__":
    main()
