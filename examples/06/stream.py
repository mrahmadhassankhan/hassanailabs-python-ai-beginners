import time

answer = "Loops print answers piece by piece."
for letter in answer:
    print(letter, end="", flush=True)
    time.sleep(0.03)
print()
