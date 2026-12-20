# Bonus exercise 18: a token report tool for the command line

Write `token_report.py`, a command-line tool built with `argparse`:

```
python token_report.py notes.txt --top 3 --chars-per-token 4
```

It reads the file, then prints the number of characters, the estimated tokens (`math.ceil(chars / chars_per_token)`),
the `--top` most common words (with `Counter`), and how long the report took (with `time.perf_counter`), for example:

```
notes.txt: 240 characters, about 60 tokens
Top words: the (9), a (5), model (4)
Took 0.0002 s
```

`--top` defaults to 5 and `--chars-per-token` to 4. Try `python token_report.py --help`. A small `notes.txt` is
in the solution's comments for testing. A solution is in `bonus-solution.py`.
