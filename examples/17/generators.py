def count_up(limit):
    n = 1
    while n <= limit:
        yield n
        n += 1


numbers = count_up(3)
print(type(numbers).__name__)
print(next(numbers), next(numbers))
print(list(numbers))
print(list(count_up(5)))
