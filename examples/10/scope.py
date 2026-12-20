count = 0


def add_one():
    global count
    count += 1


def show():
    message = "inside"
    print(message, count)


add_one()
add_one()
show()
print(count)
