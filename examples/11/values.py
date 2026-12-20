def shout(text):
    return text.upper()


for f in [shout, str.lower, len]:
    print(f("Hello"))
double = lambda x: x * 2
print(double(5))
words = ["banana", "Kiwi", "apple"]
print(sorted(words), sorted(words, key=str.lower))
print(sorted(words, key=len))
pairs = [("ali", 72), ("sara", 95), ("mina", 88)]
print(sorted(pairs, key=lambda p: p[1], reverse=True))
