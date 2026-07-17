# Write a Queue class backed by 
# collections.deque with enqueue/dequeue.

from collections import deque


class Queue:

    def __init__(self):
        self.queue = deque()

    def is_empty(self):
        return not self.queue

    def enqueue(self,item):
        self.queue.append(item)
    
    def peek(self):
        if self.is_empty():
            return None
        return self.queue[0]
    
    def dequeue(self,item):
        if self.is_empty():
            return None
        return self.queue.popleft()
    

queue = Queue()
print(queue.is_empty())
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
print(queue.peek())