def get_time(city: str) -> str:
    """Return a pretend local time for a city."""
    return f"It is 10:00 in {city}."


def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


TOOLS = {"get_time": get_time, "add": add}

# A model answers with a tool name and its arguments, like this:
call = {"name": "add", "args": {"a": 2, "b": 3.5}}
tool = TOOLS[call["name"]]
print(tool(**call["args"]))
call = {"name": "get_time", "args": {"city": "Lagos"}}
print(TOOLS[call["name"]](**call["args"]))
