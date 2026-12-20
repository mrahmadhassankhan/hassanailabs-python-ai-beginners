import math
import random
import statistics

print(math.sqrt(16), math.ceil(2.1), math.floor(2.9), round(math.pi, 4))
random.seed(42)
print(round(random.random(), 3), random.randint(1, 6), random.choice(["red", "green", "blue"]))
items = [1, 2, 3, 4, 5]
random.shuffle(items)
print(items)
scores = [72, 95, 58, 88, 91]
print(statistics.mean(scores), statistics.median(scores))
