# Exercise 3: a token and rate-limit calculator
# Change each 0 to a calculation. Run: python check.py

text = "Large language models read text as tokens, not as words."

# 1. chars: the number of characters in text (use len)
chars = len(text)

# 2. tokens: chars divided by 4, rounded DOWN to a whole number (use //)
tokens = chars // 4

# 3. A free plan allows 10 requests a minute, and you have 47 questions.
questions = 47
per_minute = 10
minutes = questions // per_minute  # how many FULL minutes of 10 requests (use //)
left_over = questions % per_minute  # the questions left after those minutes (use %)

# 4. Each question costs 0.15 cents (an example price). total = questions times cost,
#    rounded to 2 decimal places (use round)
cost = 0.15
total = round(questions * cost, 2)

print(f"{chars} characters, about {tokens} tokens")
print(f"{minutes} full minutes, then {left_over} questions left over")
print(f"Total: {total} cents")
