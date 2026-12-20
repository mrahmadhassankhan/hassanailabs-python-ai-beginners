# Exercise 7: clean a message before it goes to an AI model
# Change each value on the right. Run: python check.py

message = "   Hi!! Can you SUMMARISE this, please?   "

# 1. clean: message with the spaces at both ends removed, in lower case
clean = message.strip().lower()

# 2. is_question: True if clean ends with "?", otherwise False
is_question = clean.endswith("?")

# 3. no_punct: clean without the characters ! ? and ,  (use replace)
no_punct = clean.replace("!", "").replace("?", "").replace(",", "")

# 4. words: the list of words in no_punct (use split)
words = no_punct.split()

# 5. first_word and last_word: the first and the last word (use indexes)
first_word = words[0]
last_word = words[-1]
