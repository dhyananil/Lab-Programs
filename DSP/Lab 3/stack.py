class Stack:
	def __init__(self, capacity):
		self.capacity = capacity
		self.stack = []
		self.top = -1

	def isEmpty(self):
		return self.top == -1

	def isFull(self):
		return self.top == self.capacity - 1

	def push(self, element):
		if self.isFull():
			print("Stack Overflow")
		else:
			self.stack.append(element)
			self.top += 1

	def pop(self):
		if self.isEmpty():
			return "Stack Underflow"
		else:
			self.top = self.top - 1
			return self.stack.pop()

	def peep(self):
		return self.stack[self.top]

	def parenthesis(self):
		self.stack = []
		self.top = -1
		exp = input("Enter the expression: ")
		pairs = {")": "(", "}": "{", "]": "["}
		for ch in exp:
			if ch in "({[":
				self.push(ch)
			elif ch in ")}]":
				if self.isEmpty() or self.pop() != pairs[ch]:
					print("Not Balanced Expression")
					return
		if self.isEmpty():
			print("Balanced Expression")
		else:
			print("Not Balanced Expression")

	def postfix(self):
		self.stack = []
		self.top = -1
		exp = input("Enter the expression: ")
		for ch in exp:
			if ch.isdigit():
				self.push(int(ch))
			else:
				b = self.pop()
				a = self.pop()

				if ch == "+":
					return a + b
				elif ch == "-":
					return a - b
				elif ch == "*":
					return a * b
				elif ch == "/":
					return a / b

n = int(input("Enter the capacity of the stack: "))
s = Stack(n)
while True:
	print("\t1) Push\n\t2) Pop\n\t3) Peep\n\t4) Is Empty?\n\t5) Is Full?\n\t6) Parenthesis Checking\n\t7) Postfix Checking\n\t8) Exit")
	chc = int(input(">>> "))
	if chc == 1:
		element = int(input("Enter the element to push: "))
		s.push(element)
	elif chc == 2:
		print("Popped Element:", s.pop())
	elif chc == 3:
		print("Top Element:",s.peep())
	elif chc == 4:
		print(s.isEmpty())
	elif chc == 5:
		print(s.isFull())
	elif chc == 6:
		s.parenthesis()
	elif chc == 7:
		print("Result = ", s.postfix())
	elif chc == 8:
		break
	else:
		print("Enter Correct Choice")
		continue