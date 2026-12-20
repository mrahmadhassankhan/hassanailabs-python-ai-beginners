def average_word_length(text):
    words = text.split()
    total = 0
    for word in words:
        total += len(word)
    return total / len(words)
