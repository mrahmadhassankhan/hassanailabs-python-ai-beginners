# Exercise 19 explained

```python
EMAIL = r"[\w.+-]+@[\w-]+\.[\w.]+"
PHONE = r"\+?\d[\d -]{7,}\d"
```

`[\w.+-]+` means one or more letters, digits, underscores, dots, pluses or dashes. `\+?` is an optional plus sign
(the backslash makes `+` a plain character), and `{7,}` means seven or more. Requiring at least 9 characters of
digits and spaces is what keeps short numbers like 3 or 2026 safe.

Emails go first because an email can contain digits that the phone pattern might grab.

`parse_label` uses a group, the brackets in `(\w+)`, to pull out just the label, and returns None when the model did
not follow the format: models sometimes do not, so always handle that case.

`re.fullmatch` checks the whole string, so `"my ORD-123456"` fails. `re.search` would have accepted it.

Real apps redact personal data like this before logging prompts or sending them to an outside service. Patterns
catch common formats, not every possible one, so they are a safety net, not a guarantee.
