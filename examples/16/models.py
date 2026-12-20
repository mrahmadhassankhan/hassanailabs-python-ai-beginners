class Model:
    def __init__(self, name):
        self.name = name

    def generate(self, prompt):
        return f"[{self.name}] {prompt}"


class EchoModel(Model):
    def generate(self, prompt):
        return f"[{self.name}] You said: {prompt}"


class ShoutModel(Model):
    def __init__(self, name, marks=1):
        super().__init__(name)
        self.marks = marks

    def generate(self, prompt):
        return super().generate(prompt).upper() + "!" * self.marks


for model in [Model("base"), EchoModel("echo"), ShoutModel("shout", 3)]:
    print(model.generate("hello"))
print(isinstance(ShoutModel("s"), Model))
