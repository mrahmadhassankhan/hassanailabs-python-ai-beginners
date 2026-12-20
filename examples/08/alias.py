a = [1, 2, 3]
b = a              # b is another name for the SAME list
b.append(4)
print(a)
c = a.copy()       # a new list with the same items
c.append(5)
print(a, c)
stack = []
stack.append("page 1")
stack.append("page 2")
print(stack.pop(), stack)
