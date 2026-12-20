print(issubclass(ZeroDivisionError, ArithmeticError), issubclass(ArithmeticError, Exception))
print(issubclass(KeyError, LookupError), issubclass(IndexError, LookupError))
try:
    {"a": 1}["b"]
except LookupError as e:
    print("Caught a", type(e).__name__, e)
