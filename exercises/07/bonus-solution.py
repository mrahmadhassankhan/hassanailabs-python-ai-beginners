# Bonus 7: initials, a username slug, and a palindrome test.
full = input("Full name? ")
parts = full.split()                     # split() ignores extra spaces

initials = ""
for part in parts:
    initials += part[0].upper() + "."
print("Initials:", initials)
print("Username:", "-".join(parts).lower())
print("Reversed:", " ".join(parts)[::-1])

word = input("A word? ").strip().lower()
if word == word[::-1]:
    print(f"{word} is a palindrome")
else:
    print(f"{word} is not a palindrome")
