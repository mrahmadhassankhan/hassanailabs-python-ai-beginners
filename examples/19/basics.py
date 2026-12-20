import re

text = "Order 4521 shipped on 2026-12-19. Call 555-0142."
match = re.search(r"\d+", text)
print(match.group(), match.start())
print(re.findall(r"\d+", text))
print(re.findall(r"\d{4}-\d{2}-\d{2}", text))
print(re.search(r"\d{3}-\d{4}", text).group())
print(re.findall(r"[A-Z]\w+", text))
