# Write a Stack class with push, pop, peek, is_empty
#  backed by a Python list.

class Stack:

    def __init__(self):
        self.lst = []

    def is_empty(self):
        print(self.lst)
        return not self.lst
    
    def push(self,item):
        return self.lst.append(item)
    
    def peek(self):
        if self.is_empty():
            return None
        return self.lst[-1]
    
    def pop(self):
        if self.is_empty():
            return None
        return self.lst.pop()
     

stack = Stack()
print(stack.is_empty())
stack.peek()
stack.push(2)
stack.push(3)
stack.push(1)
stack.pop()
stack.peek()
stack.pop()
stack.peek()
stack.pop()
stack.peek()