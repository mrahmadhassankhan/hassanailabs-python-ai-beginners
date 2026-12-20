def set_temperature(value):
    if not 0 <= value <= 2:
        raise ValueError(f"temperature must be between 0 and 2, not {value}")
    return value


print(set_temperature(0.7))
try:
    set_temperature(5)
except ValueError as e:
    print("Error:", e)
