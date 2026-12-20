import time
from datetime import date, timedelta

launch = date(2026, 12, 25)
print(launch.strftime("%A %d %B %Y"))
print(launch + timedelta(days=7))
print((launch - date(2026, 12, 19)).days, "days to go")
start = time.perf_counter()
time.sleep(0.2)
print(f"slept {time.perf_counter() - start:.1f} s")
