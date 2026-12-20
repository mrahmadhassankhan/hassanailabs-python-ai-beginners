class ChatBot:
    """A chatbot that remembers the conversation."""

    def __init__(self, name, reply_fn):
        self.name = name
        self.reply_fn = reply_fn           # any function that turns a prompt into an answer
        self.history = []

    def ask(self, text):
        self.history.append(("user", text))
        lines = []
        for role, message in self.history:
            lines.append(f"{role}: {message}")
        answer = self.reply_fn("\n".join(lines))
        self.history.append(("model", answer))
        return answer

    def __str__(self):
        return f"{self.name} ({len(self.history)} messages)"


def practice_reply(prompt):
    """A practice model: it only says how many messages it can see."""
    return f"(practice) I can see {len(prompt.splitlines())} message(s)."


bot = ChatBot("StudyBot", practice_reply)
print(bot.ask("Hi!"))
print(bot.ask("What is a class?"))
print(bot)
