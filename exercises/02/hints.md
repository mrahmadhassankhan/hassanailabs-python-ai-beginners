# Exercise 2 hints

1. Text goes in quotes: `bot_name = "StudyBot"`. Numbers do not: `max_words = 40`.
2. An f-string starts with the letter f before the quote: `f"..."`. Inside it, a name in curly brackets, like
   `{bot_name}`, is replaced by its value.
3. The whole line is `prompt = f"You are {bot_name}. Answer in at most {max_words} words."` Check the full stops and
   spaces: the text must match exactly.
