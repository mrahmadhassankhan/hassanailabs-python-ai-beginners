raw = ["Where is my order?", "", "  refund please ", "Where is my order?", "HELP"]
cleaned = [q.strip().lower() for q in raw if q.strip()]
unique = list(dict.fromkeys(cleaned))
print(cleaned)
print(unique)
print({q: len(q.split()) for q in unique})
