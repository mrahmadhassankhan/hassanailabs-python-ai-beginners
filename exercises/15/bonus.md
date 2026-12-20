# Bonus exercise 15: log a prompt builder

Copy the fixed `build_prompt` into `logged_prompt.py` and add logging:

- `logging.info` the number of lines in the prompt and its number of characters,
- `logging.debug` the whole prompt.

Set the level with `logging.basicConfig(level=...)`. Run once with `logging.INFO` (you see one line), then with
`logging.DEBUG` (you also see the prompt). Real AI apps log the size of every prompt this way, to find out why a
request was slow or expensive, without printing secrets to the user. A solution is in `bonus-solution.py`.
