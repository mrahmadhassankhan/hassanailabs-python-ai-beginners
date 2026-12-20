# Exercise 27 hints

1. `build_question`: `context = "\n".join(f"[{c['source']}] {c['text']}" for _, c in found)`, then return
   `f"Context:\n{context}\n\nQuestion: {question}"`. The `_` skips the score in each pair.
2. `sources`: a set comprehension removes repeats: `{c["source"] for _, c in found}`. Then `sorted(...)` and
   `", ".join(...)`.
3. `ask`: follow the four steps in the docstring. Build the list to send with
   `trim(history) + [message("user", build_question(question, found))]`, and add the plain question and the answer
   to `history` in both cases, found or not.
