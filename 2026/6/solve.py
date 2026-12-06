#!/usr/bin/python3

import heapq

def loadLink(filename):
	sanitize = ""
	link = []
	lines = open(filename).read().strip().split("\n")
	for line in lines:
		lnk = line.split("-")
		num = lnk[1].split(",")
		for n in num:
			sanitize = sanitize + lnk[0] + "-" + n + "\n"
	lines = sanitize.strip().split("\n")
	for line in lines:
		lnk = line.split("-")
		link.append([int(lnk[0]), int(lnk[1])])
	return link

def countNode(lnk):
	maximum = 0
	for l in lnk:
		if l[0] > maximum:
			maximum = l[0]
	return maximum

class Node:
	neighbor = []
	def __init__(self, index, lnk):
		self.neighbor = []
		for l in lnk:
			if l[0] == index:
				if l[1] not in self.neighbor:
					self.neighbor.append(l[1])
			elif l[1] == index:
				if l[0] not in self.neighbor:
					self.neighbor.append(l[0])
			if len(self.neighbor) == 4:
				break
		self.neighbor.sort()
		#print("Node("+str(index)+"): "+str(self.neighbor))

	def isCorner(self):
		if len(self.neighbor) == 2:
			return True
		return False

class Graph:
	node = {}
	corner = []
	def __init__(self, filename):
		lnk = loadLink(filename)
		length = countNode(lnk)
		self.node = {}
		self.corner = []
		for i in range(0, length+1):
			node = Node(i, lnk)
			if len(node.neighbor) < 2:
				continue
			self.node[i] = node
			if node.isCorner():
				self.corner.append(i)

	def findSmallestArray(self, list):
		mini = 4209999999
		i = 0
		index = -1
		while i < len(list):
			if len(list[i]) < mini:
				index = i
				mini = len(list[i])
			i = i + 1
		return index

	def sortPath(self, path):
		ret = []
		i = 0
		while i < len(path):
			if path[i] == None:
				path.pop(i)
				i = 0
				continue
			i = i + 1
		while len(path) > 0:
			index = self.findSmallestArray(path)
			ret.append(path[index])
			path.pop(index)
		return ret

	def dijkstra(self, start, dest):
		# Initialise les distances à l'infini
		distances = {vertex: float('infinity') for vertex in self.node}
		distances[start] = 0
		# La file de priorité stocke des tuples de (distance, nœud)
		pq = [[0, start]]
		while pq:
			# Extraire le nœud avec la plus petite distance
			current_distance, current_vertex = heapq.heappop(pq)
			# Ignorer si nous avons déjà trouvé un meilleur chemin
			if current_distance > distances[current_vertex]:
				continue
			# Vérifier les voisins
			for neighbor in self.node[current_vertex].neighbor:
				distance = current_distance + 1
				if distance < distances[neighbor]:
					#print("Neighbor: "+str(neighbor))
					distances[neighbor] = distance
					heapq.heappush(pq, [distance, neighbor])
					if neighbor == dest:
						return distance
		return 0

	def path(self, fr, to, trace=None):
		if fr == None or fr < 1 or fr not in self.node:
			return None
		if trace == None:
			trace = []
		trace.append(fr)
		#print("From:"+str(fr)+" To:"+str(to))
		if fr == to:
			return trace
		f = self.node[fr]
		pathway = [999999, 0]
		index = 0
		for n in f.neighbor:
			if n in trace:
				index = index + 1
				continue
			distance = self.dijkstra(n, to)
			if distance < pathway[0]:
				pathway[0] = distance
				pathway[1] = index
			index = index + 1
		#trace.append(f.neighbor[pathway[1]])
		return self.path(f.neighbor[pathway[1]], to, trace.copy())


	def to_string(self): # Turn into grid
		ret = ""
		ref = self.corner[0]
		print("Corners:"+str(self.corner))
		visited = []
		path = []
		for i in range(1, 4):
			path.append(self.path(ref, self.corner[i]))
		path = self.sortPath(path)
		scan_left = path[1]
		scan_right = self.path(path[0][-1], path[-1][-1])
		print("ScanLeft: "+str(scan_left))
		print("ScanRight: "+str(scan_right))
		line = 0
		while line < len(scan_left):
			scan = self.path(scan_left[line], scan_right[line])
			for s in scan:
				ret = ret + str(s) + " "
			ret = ret.strip() + '\n'
			line = line + 1
		return ret.strip()

	def to_grid(self):
		map = self.to_string()
		grid = []
		map = map.split("\n")
		for line in map:
			node = line.split(" ")
			lst = []
			for n in node:
				lst.append(int(n))
			grid.append(lst)
		return grid

def rotateGrid(grid):
	h = len(grid)
	w = len(grid[0])
	ret = []
	for j in range(0, w):
		l = []
		for i in range(0, h):
			l.append(-1)
		ret.append(l)
	for j in range(0, h):
		for i in range(0, w):
			ret[i][h-(j+1)] = grid[j][i]
	return ret

def getNode(grid, node):
	h = len(grid)
	w = len(grid[0])
	for j in range(0, h):
		for i in range(0, w):
			if grid[j][i] == node:
				print("Node "+str(node)+" @ "+str(i)+","+str(j))
				return [i, j]

def printGrid(grid):
	for g in grid:
		s = ""
		for n in g:
			s = s + str(n) + " "
		print(s)

def subCoord(ca, cb):
	return [ca[0] - cb[0], ca[1] - cb[1]]

def addCoord(ca, cb):
	return [ca[0] + cb[0], ca[1] + cb[1]]

filename = "input.txt"
#filename = "test1.txt"
g = Graph(filename)
#map = g.to_string()
#print(map)
grid = g.to_grid()
h = len(grid)
w = len(grid[0])
print("Height:"+str(h))
print("Width:"+str(w))
middle_node = grid[int(h/2)+(h%2)-1][int(w/2)+(w%2)-1]
print("Middle node = "+str(middle_node))

rot = 0
base = [[47, 30], [29, 59], [56, 35]]

while rot < 4:
	a = getNode(grid, 1)
	b = getNode(grid, 2)
	c = getNode(grid, 3)
	d = getNode(grid, 2026)
	e = base[0]
	f = addCoord(base[0], subCoord(b, a))
	g = addCoord(base[0], subCoord(c, a))
	h = addCoord(base[0], subCoord(d, a))
	if f == base[1] and g == base[2]:
		print("Orientation correcte")
		print("Node 2026 @ "+str(h))
		break
	grid = rotateGrid(grid)
	rot += 1
