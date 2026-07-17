# Write a Counter class from scratch with 
# increment() and get_count() — just to practice 
# __init__ and instance state.

class Counter:

    def __init__(self,lst):
        self.lst = lst
        self.dct = self.create_counter(lst)

    def create_counter(self,lst):
        dct = {}
        for item in self.lst:
            dct[item] = dct.get(item,0) + 1
        return dct
        
    def increment(self,key):
        self.dct[key] = self.dct.get(key) + 1

    def get_count(self,key):
        return self.dct.get(key) 


lst = [1,2,3,4,2,3,2,1,2,1]
count = Counter(lst)
print(count.get_count(2))