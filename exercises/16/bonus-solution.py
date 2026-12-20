# Bonus 16: a conversation that keeps only the most recent messages.


class Conversation:
    def __init__(self, system_prompt):
        self.system_prompt = system_prompt
        self.messages = []

    def add(self, role, text):
        if role not in ("user", "model"):
            raise ValueError("role must be user or model")
        self.messages.append((role, text))


class ShortConversation(Conversation):
    def __init__(self, system_prompt, max_messages):
        super().__init__(system_prompt)
        self.max_messages = max_messages

    def add(self, role, text):
        super().add(role, text)
        while len(self.messages) > self.max_messages:
            self.messages.pop(0)          # forget the oldest message

    @property
    def full(self):
        return len(self.messages) == self.max_messages


conv = ShortConversation("You are a tutor.", max_messages=3)
for i in range(1, 6):
    conv.add("user", f"message {i}")
print(conv.messages)
print(conv.full)
