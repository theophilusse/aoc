#!/usr/bin/python3

class Button:
	type = 0
	value = 0
	valueB = 0
	def __init__(self, but):
		self.type = 0
		self.value = 0
		self.valueB = 0
		if but[1].isnumeric():
			if "->" in but:
				self.type = 3
				self.value = int(but[1:-1].split("->")[0])
				self.valueB = int(but[1:-1].split("->")[1])
			else:
				self.type = 0
				self.value = int(but[1:-1])
		elif but[1] == '*' or but[1] == '/':
			if but[1] == '*':
				self.type = 1
			else:
				self.type = 2
			self.value = int(but[2:-1])
			if self.value == 0 and self.type == 2:
				raise Exception("Division by zero")
		elif but == "[oct]":
			self.type = 4
		elif but == "[bksp]":
			self.type = 5
		else:
			self.type = -1

	def butAppend(self, counter): # Type 0
		if counter == 0:
			return self.value
		c = str(counter)
		c = c + str(self.value)
		return int(c)

	def butMultiply(self, counter): # Type 1
		return counter * self.value

	def butDivide(self, counter): # Type 2
		if self.value == 0:
			return counter # Should not happend
		return int(counter / self.value)

	def butReplace(self, counter): # Type 3
		c = str(counter)
		return int(c.replace(str(self.value), str(self.valueB)))

	def butOctal(self, counter): # Type 4
		return int(oct(counter)[2:])

	def butBackspace(self, counter): # Type 5
		res = str(counter)[:-1]
		if len(res) == 0:
			return 0
		return int(res)

	def press(self, counter):
		if self.type == 0:
			return self.butAppend(counter)
		if self.type == 1:
			return self.butMultiply(counter)
		if self.type == 2:
			return self.butDivide(counter)
		if self.type == 3:
			return self.butReplace(counter)
		if self.type == 4:
			return self.butOctal(counter)
		if self.type == 5:
			return self.butBackspace(counter)
		return counter

	def to_string(self):
		if self.type == 0:
			return "[" + str(self.value) + "]"
		elif self.type == 1:
			return "[*" + str(self.value) + "]"
		elif self.type == 2:
			return "[/" + str(self.value) + "]"
		elif self.type == 3:
			return "[" + str(self.value) + "->" + str(self.valueB) + "]"
		elif self.type == 4:
			return "[oct]"
		elif self.type == 5:
			return "[bksp]"
		return ""

class Microwave():
	counter = 0
	button = []
	def __init__(self, but):
		butlist = but.split(" ")
		for b in butlist:
			self.button.append(Button(b))

	def display(self, seq):
		res = ""
		for s in seq:
			if s == -1:
				continue
			res = res + self.button[s].to_string()
		return res

	def to_string(self):
		res = ""
		for b in self.button:
			res = res + b.to_string()
		return res

	def pressSequence(self, seq):
		counter = 0
		for s in seq:
			counter = self.button[s].press(counter)
		return counter

	def sequence(self, index, base, length):
		seq = []
		for i in range(0, length):
			seq.append(-1)
		p = length - 1
		while p >= 0:
			val = int(index / pow(base, p))
			#seq[p-length] = (val % base) - 1
			seq[p-length] = (val % base) - 1
			#print("p:"+str(p))
			#print("base:"+str(base))
			#print("ac:"+str(pow(base, p)))
			#print("index:"+str(index))
			#print("val:"+str(val))
			v = pow(base, p) * val
			#print("v:"+str(v))
			index = index - v
			#input()
			p = p - 1
		return seq
		# AB 2
		# aa
		# ab
		# a
		# b
		# ba
		# bb
		#  a
		#  b
		# -

	def findAllSequence(self, length):
		seq = []
		base = len(self.button) + 1
		ttl = pow(base, length)
		i = 0
		while i < ttl:
			s = self.sequence(i, base, length)
			print(str(s)+" : "+str(i)+" : "+str(self.pressSequence(s))+" : "+self.display(s))
			if s == None:
				i = i + 1
				continue
			#input()
			seq.append(s)
			i = i + 1
		return seq

def count(microwave, sequenceLength):
	seq = microwave.findAllSequence(sequenceLength)
	value = []
	for s in seq:	
		v = microwave.pressSequence(s)
		value.append(v)
	val = list(dict.fromkeys(value))
	val.sort()
	counter = 0
	for v in val:
		print(v)
		counter = counter + v
	return counter

filename = "input.txt"
#filename = "test1.txt"
d = open(filename).read().strip()
m = Microwave(d)
print(m.to_string())
maxSequenceLength = 3
print(count(m, maxSequenceLength))
