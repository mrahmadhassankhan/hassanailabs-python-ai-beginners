secret = 7
guess = 0
tries = 0
while guess != secret:
    guess = int(input("Guess (1-10): "))
    tries += 1
    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
print(f"Correct in {tries} tries!")
