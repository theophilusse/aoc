#!/usr/bin/python3

colors = ['r', 'o', 'y', 'g', 'b', 'v']

class Block:
	bar = []
	def __init__(self, length, barcode):
		if length > len(barcode):
			return None
		self.bar = []
		i = 0
		while i < length:
			self.bar.append(barcode[i])
			i = i + 1

	def printer(self, length):
		i = 0
		p = ""
		while i < length:
			p = p + self.bar[i%len(self.bar)]
			i = i + 1
		return p
	
	def test(self, color, index, barcode):
		if barcode == None or index < 0 or index >= len(self.bar):
			return False
		b = self.bar.copy()
		b[index] = color
		index = index + len(b)
		while index < len(barcode):
			if barcode[index] != '?' and barcode[index] != color:
				return False
			index = index + len(b)
		return True

	def get(self, index):
		if index >= len(self.bar):
			return None
		return self.bar[index]
	
	def set(self, color, index, barcode=None):
		if self.bar[index] != '?':
			return False
		if barcode == None:
			self.bar[index] = color
		else:
			if self.test(color, index, barcode) == False:
				return False
			self.bar[index] = color
		return True

	def solved(self, barcode=None):
		if barcode == None:
			for c in self.bar:
				if c == '?':
					return False
		else:
			res = self.printer(len(barcode))
			i = 0
			while i < len(barcode):
				if barcode[i] != '?':
					if barcode[i] != self.bar[i%len(self.bar)]:
						return False
				i = i + 1
		return True

	def to_string(self):
		ret = ""
		i = 0
		while i < len(self.bar):
			ret = ret + self.bar[i]
			i = i + 1
		return ret

def find(barcode):
	length = 1
	while length < len(barcode) + 1:
		b = Block(length, barcode)
		print(str(length)+"/"+str(len(barcode))) ##
		i = 0
		while i < length:
			if b.get(i) == '?':
				sat = False
				ci = 0
				while ci < len(colors) and b.set(colors[ci], i, barcode) == False:
					ci = ci + 1
			i = i + 1
		if b.solved(barcode):
			return b.to_string()
		length = length + 1
	return None

#filename = "code1.txt"
filename = "input.txt"
data = open(filename).read().strip().split("\n")

counter = 0
bigcode = ""
for code in data:
	bigcode = bigcode + code
print("Code:  "+bigcode)
found = find(bigcode)
print("Found: "+found)
print("---")
counter = counter + len(found)
print(counter)
