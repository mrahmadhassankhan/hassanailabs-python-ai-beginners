# Bonus exercise 19: reformat dates and count words

1. Write `to_uk_dates(text)` that turns every date like `2026-12-19` into `19/12/2026`, using `re.sub` with three
   groups and a replacement that refers to them: `r"\3/\2/\1"`.
2. Write `word_count(text)` that counts words with `re.findall(r"\b\w+\b", text)`. `\b` is a word boundary.
   Compare with `len(text.split())` on `"Hello,world! It's 2026."`: why do they differ?

A solution is in `bonus-solution.py`.
