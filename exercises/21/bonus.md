# Bonus exercise 21: how much does temperature change the answer?

This one needs your own free key from Google AI Studio, in a `.env` file (see `examples/21/.env.example`).

Write `temperatures.py` that asks the same question three times at `temperature=0` and three times at
`temperature=1.5`, using `generate()` from `examples/21/gemini.py`, and prints the six answers. Use a question with
many good answers, like "Suggest a name for a coffee shop. Answer with the name only."

What do you notice? Low temperature: the same or very similar answers. High temperature: more variety.
(With the practice server the answers never change, because it is not an AI.) A solution is in `bonus-solution.py`.
