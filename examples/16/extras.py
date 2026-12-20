from dataclasses import dataclass


class Temperature:
    def __init__(self, value):
        self._value = value               # a leading underscore: "private", by convention

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new):
        if not 0 <= new <= 2:
            raise ValueError("temperature must be between 0 and 2")
        self._value = new


@dataclass
class Message:
    role: str
    text: str


t = Temperature(0.7)
t.value = 1.2
print(t.value)
m = Message("user", "Hi")
print(m, m.role, m == Message("user", "Hi"))
