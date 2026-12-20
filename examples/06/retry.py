import time

wait = 0.5
for attempt in range(1, 6):
    status = "busy" if attempt < 3 else "ok"   # pretend the service is busy twice
    print(f"Attempt {attempt}: {status}")
    if status == "ok":
        print("Got the answer!")
        break
    print(f"  waiting {wait} s, then retry")
    time.sleep(wait)
    wait *= 2
else:
    print("Gave up after 5 attempts.")
