stack = []

stack.append('A')
stack.append('B')
stack.append('C')

print("STACK:", stack)

lastElement = stack[-1]
print("Last Element:", lastElement)

print("Size of Stack", len(stack))

poppedElement = stack.pop()
poppedElement = stack.pop()
poppedElement = stack.pop()

print("Popped Element:", poppedElement)

print("STACK after pop:", stack)
isEmpty = not bool(stack)
print("Is Stack Empty?", isEmpty)

print("\n--- Stack Class Implementation ---\n")

class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0
    
    def push(self, element):
        self.items.append(element)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            return "Stack is empty"
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            return "Stack is empty"

    def size(self):
        return len(self.items)

StackObj = Stack()

StackObj.push('X')
StackObj.push('Y')
StackObj.push('Z')
print("Top Element:", StackObj.peek())
print("Current Stack Size:", StackObj.size())
print("Current Stack Items:", StackObj.items)
StackObj.pop()
StackObj.pop()
StackObj.pop()
StackObj.push(1)

print("Stack after operations:", StackObj.items)

