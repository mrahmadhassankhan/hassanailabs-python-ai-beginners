tasks = ["read", "code"]
tasks.append("test")
tasks.insert(0, "plan")
print(tasks)
tasks.remove("read")
last = tasks.pop()
print(last, tasks)
del tasks[0]
print(tasks)
