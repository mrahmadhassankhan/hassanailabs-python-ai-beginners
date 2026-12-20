# Exercise 19 hints

1. Always write patterns as raw strings: `r"..."`. An email pattern that works here: `r"[\w.+-]+@[\w-]+\.[\w.]+"`
   (name characters, an @, a domain, a dot, the rest).
2. The phone description becomes `r"\+?\d[\d -]{7,}\d"`. `re.sub(pattern, "[EMAIL]", text)` returns the new text;
   do it for emails, then for phones, on the result.
3. `re.search(r"Label:\s*(\w+)", reply)` gives a match or None. Check for None before `match.group(1)`. For the
   order id, `re.fullmatch(r"ORD-\d{6}", text) is not None` is True or False.
