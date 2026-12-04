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

program_file = "input.txt"
f = open(program_file)
d = [d.strip() for d in f.read()]

pcp = 0
prog = ""
while len(d) != 0:
    maximum = [-1, 0]
    i = 0
    while i < len(d):
        val = compare(table[pcp % 6], d[i])
        if val > maximum[1]:
            maximum[0] = i
            maximum[1] = val
        i = i + 1
    prog = prog + d[maximum[0]]
    pcp += maximum[1]
    d.pop(maximum[0])

print(prog)
pcp = 0
pc = 0
length = len(prog)
while pc < length:
    a = table[pcp % 6]
    b = prog[pc]
    pc = pc + 1
    pcp = pcp + compare(a, b)
print(pcp)
