# Exercise 7 hints

1. Methods can be chained: `message.strip().lower()` first removes the spaces, then lowers the letters.
2. `clean.endswith("?")` already gives True or False, so `is_question = clean.endswith("?")`. `replace` can be chained
   too: `clean.replace("!", "").replace("?", "")...`
3. `split()` with no argument splits on any spaces. Index `[0]` is the first item and `[-1]` the last.
