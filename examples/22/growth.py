sent = 0
history_chars = 0
for turn in range(1, 6):
    history_chars += 400               # each question and answer adds about 400 characters
    sent += history_chars // 4         # the WHOLE history is sent again every turn
    print(f"turn {turn}: this request about {history_chars // 4} tokens, all requests {sent}")
