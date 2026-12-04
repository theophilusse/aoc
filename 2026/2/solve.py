#!/usr/bin/python3

table = [ 'r', 'o', 'y', 'g', 'b', 'v' ]

def idx(a):
    i = 0
    while table[i] != a:
        i = i + 1
    return i

def compare(a, b):
    if a not in table or b not in table:
        return 0
    base = idx(a)
    if a == b:
        return 6
    i = base
    while a != b:
        i = i + 1
        a = table[i % 6]
    return i - base

f = open("input.txt")
d = f.read()

pcp = 0
pc = 0
length = len(d)
while pc < length:
    a = table[pcp % 6]
    b = d[pc]
    pc = pc + 1
    pcp = pcp + compare(a, b)
print(pcp)
