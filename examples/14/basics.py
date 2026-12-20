try:
    number = int(input("A number: "))
    print(100 / number)
except ValueError:
    print("That was not a number.")
except ZeroDivisionError:
    print("Zero is not allowed.")
print("The program carries on.")
