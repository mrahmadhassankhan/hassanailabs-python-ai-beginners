import re

print(re.findall(r"[^aeiou\s]", "ai is fun"))
print(re.findall(r"\bcat\b", "cat catalog concat cat"))
print(re.findall(r"\d{2,4}", "1 12 123 12345"))
print(re.findall(r"cat|dog", "a cat and a dog"))
