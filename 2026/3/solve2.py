#!/usr/bin/python3

class Grid:
    grid = []
    w = 0
    h = 0
    def load(self, input_file):
        self.grid = []
        try:
            d = open(input_file).read()
            if len(d) <= 0:
                return None
        except:
            return None
        d = d.split("\n")
        for e in d:
            print(e)
            self.h = self.h + 1
            self.grid.append(e)
        self.w = len(d[0])
        return len(d)

    def get(self, x, y):
        if x < 0 or x >= self.w:
            return None
        if y < 0 or y >= self.h:
            return None
        #print("Get @ x:"+str(x)+" y:"+str(y))
        try:
            return self.grid[y][x]
        except IndexError:
            print(x)
            print(y)
            print("OUT OF RANGE")
            print(self.grid)
            quit()
        except:
            print("ERROR")
            quit()

    def get_angle(self, x, y, index, size, angle):
        #print("Get_ANGLE x:"+str(x)+" y:"+str(y)+" index:"+str(index)+" size:"+str(size)+" angle:"+str(angle))
        match index:
            case 0:
                i = x + (size - angle)
                j = y + angle
            case 1:
                i = x - angle
                j = y + (size - angle)
            case 2:
                i = x + size - 2 * angle
                j = y + size
            case _:
                return None
        return self.get(i, j)


    def edge_angle(self, x, y, offset, angle):
        #print("x:"+str(x)+" y:"+str(y))
        #print("size : "+str(offset))
        #print("angle : "+str(angle))
        #input()
        index = 0
        while index < 3:
            #print("---------")
            #print(self.get_angle(x, y, index, offset, angle))
            if self.get_angle(x, y, index, offset, angle) != '#':
                #print("Not found")
                return False
            index = index + 1
        #print("Found")
        return True

    def square(self, x, y, size):
        if size == 0:
            return 0
        counter = 0
        angle = 0
        while angle < size:
            #print("ANGLE = "+str(angle))
            if self.edge_angle(x, y, size, angle) == True:
                counter = counter + 1
                #print("New square")
            angle = angle + 1
        return counter

def count_squares(filename):
    g = Grid()
    #g.load("input.txt")
    if g.load(filename) == False:
        return 0
    i = 0
    j = 0
    print(g.w)
    print(g.h)
    counter = 0
    while j < g.h:
        i = 0
        while i < g.w:
            if g.get(i, j) == '#':
                offset = 1
                #while offset + i < g.w * 2:
                while offset < g.w:
                    val = g.square(i, j, offset)
                    #if val != 0:
                    #    print(str(val)+" squares of " + str(offset))
                    counter = counter + val
                    offset = offset + 1
            i = i + 1
        j = j + 1
    print(counter)
    print("---")
    return counter

i = 11
c = []
while i < 15:
    c.append(count_squares("grid"+str(i)+".txt"))
    i = i + 1
print(c)
count_squares("input.txt")
