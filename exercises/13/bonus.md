# Bonus exercise 13: index a folder of notes

The folder `notes/` holds three text files. Write `index_notes.py` that:

1. finds every `.txt` file in `notes/` with `Path("notes").glob("*.txt")`, in sorted order,
2. counts the words in each file,
3. saves an index to `index.json` like `{"files.txt": 15, "lists.txt": 14, "python.txt": 14}` (with `indent=2`),
4. and writes the same data to `index.csv` with `csv.DictWriter` and the columns `file,words`.

An index of your notes is the first step of the "ask your notes" project in lessons 25 and 27.
A solution is in `bonus-solution.py`.
