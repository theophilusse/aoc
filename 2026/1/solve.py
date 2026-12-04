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

def maximum(l):
    maxi = 0
    for e in l:
        if e[1] > maxi:
            maxi = e[1]
            i = e[0]
    return i

a = maximum(stack.items())
stack.pop(a)
b = maximum(stack.items())
stack.pop(b)
c = maximum(stack.items())
print(int(a) * int(b) * int(c))
