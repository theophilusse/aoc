#!/usr/bin/python3

from collections import deque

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
		self.button = []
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
			if s == -1:
				continue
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
			v2 = (val % base) - 1
			if v2 != -1:
				counter = self.button[v2].press(counter)
			#if counter >= 10000:
			#	return -1
			v = p2 * val
			index = index - v
			#p = p + 1
			p = p - 1
		return counter


	from collections import deque

	def findSequence(self):
		max_length = len(self.button) * 4
		start = 0

		# counter -> séquence d'indices des boutons
		paths = {start: []}
		queue = deque([start])

		while queue:
			counter = queue.popleft()
			path = paths[counter]

			if len(path) >= max_length:
				continue

			for button_index, button in enumerate(self.button):
				result = button.press(counter)

				# Même règle que pressSequence : dépassement interdit.
				if result < 0 or result >= 10000:
					continue

				if result not in paths:
					new_path = path + [button_index]
					paths[result] = new_path
					queue.append(result)

		for value in sorted(paths):
			print(
				f"{value}/9999:"
				f"{self.display(paths[value])} = {value}"
			)

		return sorted(paths)


	def findSequence_old2(self):
		seq = []
		base = len(self.button)
		#length = base + int(base / 3)
		#length = base
		#length = int(base / 2)
		length = base + 4
		ttl = pow(base, length)
		i = 0
		lst = []
		while i < ttl:
			#v = self.sequence(i, base, length)
			s = self.getSequence(i, base, length)
			v = self.pressSequence(s)
			if v not in lst and v < 10000:
				lst.append(v)
				print(str(v)+"/9999:"+str(i)+"/"+str(ttl)+":"+self.display(self.getSequence(i, base, length))+" = "+str(self.pressSequence(self.getSequence(i, base, length))))
			i = i + 1
		#val = list(dict.fromkeys(lst))
		lst.sort()
		return lst

	def findSequence_old(self, value):
		seq = []
		base = len(self.button)
		#length = base + int(base / 3)
		length = base
		#length = int(base / 2)
		ttl = pow(base, length)
		i = 0
		while i < ttl:
			v = self.sequence(i, base, length)
			#vv = self.getSequence(i, base, length)
			#vvv = self.pressSequence(vv)
			#print(str(vv)+" "+str(vvv))
			if v == value:
				print(str(v)+"/9999:"+str(i)+":"+self.display(self.getSequence(i, base, length))+" = "+str(self.pressSequence(self.getSequence(i, base, length))))
				return v
			i = i + 1
		return 0

def count(microwave):
	return sum(microwave.findSequence())

filename = "input.txt"
#filename = "test1.txt"
d = open(filename).read().strip()
m = Microwave(d)
print(m.to_string())
result = count(m) 
print(result)
