#!/usr/bin/python3

class Node:
	type = -1
	vec = [0, 0]
	link = ["", ""]
	pos = [-1, -1]
	def __init__(self, line):
		self.type = -1
		self.vec = [0, 0]
		self.link = ["", ""]
		self.pos = [-1, -1]
		blk = line.strip().split(" ")
		if "at" in line:
			self.type = 0
			self.vec[0] = int(blk[3].split(",")[0])
			self.vec[1] = int(blk[3].split(",")[1])
			return
		if "from" in line:
			self.type = 1
			self.vec[0] = int(blk[2].split(",")[0])
			self.vec[1] = int(blk[2].split(",")[1])
			self.link[0] = blk[4]
			return	
		if "between" in line:
			self.type = 2
			self.link[0] = blk[3]
			self.link[1] = blk[5]
			return

def subVec(a, b):
	return [a[0] - b[0], a[1] - b[1]]

def addVec(a, b):
	return [a[0] + b[0], a[1] + b[1]]

def divVec(a, b):
	if b == 0:
		return a
	return [int(a[0] / b), int(a[1] / b)]

class Map:
	nodes = {}
	def __init__(self, filename):
		line = open(filename).read().strip().split("\n")
		for l in line:
			self.nodes[l.split(" ")[0]] = Node(l)

	def getPosition(self, label):
		try:
			node = self.nodes[label]
		except:
			return None
		if node.pos[0] != -1 and node.pos[1] != -1:
			return node.pos
		if node.type == 0:
			node.pos = [node.vec[0], node.vec[1]]
			return node.pos
		if node.type == 1:
			a = self.getPosition(node.link[0])
			if a == None:
				return None
			node.pos = addVec(a, node.vec)
			return node.pos
		if node.type == 2:
			a = self.getPosition(node.link[0])
			if a == None:
				return None
			b = self.getPosition(node.link[1])
			if b == None:
				return None
			c = divVec(subVec(b, a), 2)
			node.pos = addVec(a, c)
			return node.pos
		return None

	def try_resolve(self, label):
		node = self.nodes[label]
		if node.pos != [-1, -1]:
			return False  # déjà résolu
		if node.type == 0:
			node.pos = node.vec[:]
			return True
		if node.type == 1:
			other = self.nodes.get(node.link[0])
			if other is None:
				return False
			if other.pos != [-1, -1]:
				node.pos = addVec(other.pos, node.vec)
				return True
			return False
		if node.type == 2:
			a = self.nodes.get(node.link[0])
			b = self.nodes.get(node.link[1])
			if a is not None and b is not None:
				if a.pos != [-1, -1] and b.pos != [-1, -1]:
					sums = addVec(a.pos, b.pos)
					if sums[0] % 2 or sums[1] % 2:
						raise ValueError(f"Milieu non entier pour {label}")
					node.pos = [sums[0] // 2, sums[1] // 2]
					return True
			return False
		return False

	def resolve_forward(self):
		changed = True
		while changed:
			changed = False
			for label in self.nodes:
				if self.try_resolve(label):
					changed = True
		unresolved = [
			label for label, node in self.nodes.items()
			if node.pos == [-1, -1]
		]
		return unresolved


def display(map, label):
	pos = map.getPosition(label)
	return "Position of "+label+" @ "+str(pos[0])+","+str(pos[1])

def getAllPosition(map):
	keys = map.nodes.keys()
	p = []
	for label in keys:
		pos = map.getPosition(label)
		if pos == None:
			print("None: "+str(label))
			continue
		p.append(pos)
	return p

#filename = "test1.txt"
filename = "input.txt"
map = Map(filename)

map.resolve_forward()
print(map.nodes["X"].pos)

#pos = getAllPosition(map)
#print(average(pos))
#print(csv(pos))

# Part 1
#print(display(map, "SHOVEL"))

