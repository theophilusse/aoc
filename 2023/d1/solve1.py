#!/bin/python3
file = open("puzzle.txt", "r")
data = file.read()
lines = data.split("\n")
accumulator = 0
for l in lines:
    first_num = -1
    last_num = -1
    i = 0
    for c in l:
        if c.isdigit():
            if first_num == -1:
                first_num = int(c)
                break
        i = i + 1
    last = i
    i = len(l) - 1
    while (last_num == -1 and i > -1):
        if l[i].isdigit():
            last_num = int(l[i])
            if last == i:
                last_num = ""
        i = i - 1
        
    accumulator += int(str(first_num) + str(last_num))
    print(last_num)
    print(first_num)
    print(l)
    input()
print(accumulator)