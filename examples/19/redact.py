import re

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE = re.compile(r"\+?\d[\d -]{7,}\d")


def redact(text):
    text = EMAIL.sub("[EMAIL]", text)
    return PHONE.sub("[PHONE]", text)


message = "Hi, I'm Sara (sara.k@example.com, +44 20 7946 0958). Please call me back."
print(redact(message))
reply = "Category: Billing\nReason: the user asks about a refund."
print(re.search(r"Category:\s*(\w+)", reply).group(1).lower())
