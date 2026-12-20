# Exercise 4: build a prompt from the user's answers
# Run: python check.py   (it types "black holes" and "30" for you)

# 1. Ask "Topic? " with input() and store the answer in topic
topic = input("Topic? ")

# 2. Ask "How many words? " and store the answer as a number (int) in words
words = int(input("How many words? "))

# 3. Print exactly: Explain black holes in 30 words.   (use topic and words)
print(f"Explain {topic} in {words} words.")

# 4. Print the word limit plus a margin of 10, like:  With a margin: 40
print(f"With a margin: {words + 10}")
