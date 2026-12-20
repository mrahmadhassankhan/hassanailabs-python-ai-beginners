import re

for code in ["AB-1234", "ab-1234", "AB-12345", "xAB-1234"]:
    print(code, bool(re.fullmatch(r"[A-Z]{2}-\d{4}", code)))
print(bool(re.search(r"^Hello", "Hello world")), bool(re.search(r"world$", "Hello world")))
print(bool(re.search(r"colou?r", "What colour?")), bool(re.search(r"\s", "no-spaces")))
