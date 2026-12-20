# Exercise 2: build a prompt with an f-string
# Run: python check.py

# 1. Change "____" to the text StudyBot
bot_name = "StudyBot"

# 2. Change 0 to the number 40 (a number, so no quotes)
max_words = 40

# 3. Replace "____" with an f-string that uses bot_name and max_words, so prompt is:
#    You are StudyBot. Answer in at most 40 words.
prompt = f"You are {bot_name}. Answer in at most {max_words} words."

print(prompt)
