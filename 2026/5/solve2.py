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
		return int(str(counter) + str(self.value))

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

	def revVerify(self, c):
		if len(str(c)) > 4:
			return None
		return c

	def revAppend(self, counter):
		c = str(counter)
		if c[-(len(str(self.value))):] != str(self.value):
			return None
		cc = c[:len(c)-len(str(self.value))]
		if len(cc) <= 0:
			return 0
		return self.revVerify(int(cc))

	def revMultiply(self, counter):
		if counter % self.value != 0 or self.value == 0:
			return None
		return self.revVerify(int(counter / self.value))

	def revDivide(self, counter):
		return self.revVerify(counter * self.value)

	def revReplace(self, counter):
		c = str(counter)
		if str(self.valueB) not in c:
			return None
		return self.revVerify(int(c.replace(str(self.valueB), str(self.value))))

	def revOctal(self, counter):
		try:
			val = int(str(counter), 8)
		except:
			return None
		return self.valVerify(val)

	def revBackspace(self, counter, value):
		return self.revVerify(int(str(counter) + str(value))) 

	def pressRevert(self, counter):
		res = []
		if self.type == 0:
			v = self.revAppend(counter)
			if v != None:
				res.append(v)
		elif self.type == 1:
			v = self.revMultiply(counter)
			if v != None:
				res.append(v)
		elif self.type == 2:
			v = self.revDivide(counter)
			if v != None:
				res.append(v)
		elif self.type == 3:
			v = self.revReplace(counter)
			if v != None:
				res.append(v)
		elif self.type == 4:
			v = self.revOctal(counter)
			if v != None:
				res.append(v)
		elif self.type == 5:
			i = 0
			while i < 10:
				v = self.revBackspace(counter, i)
				if v != None:
					res.append(v)
				i = i + 1
		return res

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
			if counter >= 10000:
				return -1 # Exception("Overflow")
		return counter

	def getSequence(self, index, base, length):
		seq = []
		for i in range(0, length):
			seq.append(-1)
		p = length - 1
		while p >= 0:
			p2 = pow(base, p)
			val = int(index / p2)
			seq[p-length] = (val % base) - 1
			v = p2 * val
			index = index - v
			p = p - 1
		return seq	

	def sequence(self, index, base, length):
		counter = 0
		#p = 0
		#while p < length:
		p = length - 1
		while p >= 0:
			p2 = pow(base, p)
			val = int(index / p2)
			#print(index)
			#print("val:"+str((val % base) - 1))
			#input()
			counter = self.button[(val % base) - 1].press(counter)
			if counter >= 10000:
				return -1
			v = p2 * val
			index = index - v
			#p = p + 1
			p = p - 1
		return counter

	def findSequence(self, value):
		seq = []
		base = len(self.button)
		length = base + int(base / 3)
		ttl = pow(base, length)
		i = 0
		while i < ttl:
			v = self.sequence(i, base, length)
			if v == value:
				print(str(v)+"/9999:"+str(i)+":"+self.display(self.getSequence(i, base, length))+" = "+str(v))
				return v
			i = i + 1
		return 0

def count(microwave):
	counter = 0
	i = 0
	while i < 10000:
		v = microwave.findSequence(i)
		counter = counter + v
		i = i + 1
	return counter

#filename = "input.txt"
filename = "test1.txt"
d = open(filename).read().strip()
m = Microwave(d)
print(m.to_string())
result = count(m) 
print(result)
if result == 35332647 and filename == "test1.txt":
	print("TEST PASSED")
else:
	print("WRONG NUMBER: 35332647")
