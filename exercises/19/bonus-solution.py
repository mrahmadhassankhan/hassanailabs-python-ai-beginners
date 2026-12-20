# Bonus 19: reformat dates with groups, and count words with \b.
import re


def to_uk_dates(text):
    return re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", text)


def word_count(text):
    return len(re.findall(r"\b\w+\b", text))


print(to_uk_dates("Sent 2026-12-19, due 2027-01-05."))
sample = "Hello,world! It's 2026."
print(word_count(sample), len(sample.split()))
# re counts Hello, world, It, s, 2026 = 5 (the apostrophe splits It's).
# split() only cuts at spaces, so "Hello,world!" is one piece: 3.
