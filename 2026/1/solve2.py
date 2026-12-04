#!/usr/bin/python3

f = open("input.txt")
d = f.read().split("\n")

stack = {}
for e in d:
    comp = stack.get(e)
    if comp is None:
        stack[e] = 1
        continue
    else:
        stack[e] = stack[e] + 1

def minimum(l):
    mini = None
    for e in l:
        if (mini is None or e[1] < mini) and len(e[0]) >= 1:
            mini = e[1]
            i = e[0]
    return i

a = minimum(stack.items())
stack.pop(a)
b = minimum(stack.items())
stack.pop(b)
c = minimum(stack.items())
print(int(a) * int(b) * int(c))
