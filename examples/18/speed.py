import bisect
import timeit

names = [f"user{i}" for i in range(100_000)]
lookup = set(names)
t_list = timeit.timeit(lambda: "user99999" in names, number=100)
t_set = timeit.timeit(lambda: "user99999" in lookup, number=100)
print(f"list: {t_list:.4f} s   set: {t_set:.6f} s")
print(f"the set was more than {int(t_list / t_set) // 100 * 100} times faster")
scores = [10, 25, 40, 70, 90]
print(bisect.bisect_left(scores, 40), bisect.bisect_left(scores, 50))
