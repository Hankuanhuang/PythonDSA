class Stack:
    def __init__(self): # Constructor, to create a new empty container
        self.stack = []

    def push(self, data):
        self.stack.append(data)

    def pop(self):
        if self.is_empty():
            return None
        return self.stack.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.stack[-1]

    def is_empty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)

s = Stack()

s.push(10)
s.push(20)
s.push(30)

print(s.peek())
print(s.pop())
print(s.size())
print(s.is_empty())