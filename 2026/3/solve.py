#!/usr/bin/python3

class Grid:
    grid = []
    w = 0
    h = 0
    def load(self, input_file):
        d = open(input_file).read()
        d = d.split("\n")
        for e in d:
            print(e)
            self.grid.append(e)
        self.w = len(d[0])
        self.h = len(self.grid)

    def get(self, x, y):
        if x < 0 or x >= self.w:
            return None
        if y < 0 or y >= self.h:
            return None
        return self.grid[y][x]

    def edge(self, x, y, index, offset):
        i = 0
        j = 0
        match index:
            case 0:
                val = self.get(x + offset + i, y)
                while val == '.':
                    i = i + 1
                    val = self.get(x + offset + i, y)
                if val != '#':
                    return 0
                return i
            case 1:
                val = self.get(x, y + offset + j)
                while val == '.':
                    j = j + 1
                    val = self.get(x, y + offset + j)
                if val != '#':
                    return 0
                return j
            case 2:
                val = self.get(x + offset + i, y + offset + j)
                while val == '.':
                    i = i + 1
                    j = j + 1
                    val = self.get(x + offset + i, y + offset + j)
                if val != '#':
                    return 0
                return i
        return 0

    def square(self, x, y, size):
        if size == 0:
            return False
        if self.get(x, y) == '#' and self.get(x + size, y) == '#' and self.get(x, y + size) == '#' and self.get(x + size, y + size) == '#':
            return True
        return False

g = Grid()
#g.load("input.txt")
g.load("input.txt")
i = 0
j = 0
counter = 0
while j < g.h:
    i = 0
    while i < g.w:
        offset = 0
        while offset + i < g.w:
            if g.square(i, j, offset):
                counter = counter + 1
                print("square of " + str(offset))
            offset = offset + 1
        i = i + 1
    j = j + 1
print(counter)
