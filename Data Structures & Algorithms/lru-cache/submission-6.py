from collections import OrderedDict
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity # max capacity of the cache
        self.store = OrderedDict() # an empty dictionary

    def get(self, key):
        if key not in self.store:
            return -1 # accessing a key not present in the cache
        self.store.move_to_end(key) # since you called it, it becomes lastest used and moves to the top
        return self.store[key] # and you return it 

    def put(self, key, value):
        if key in self.store: 
            self.store.move_to_end(key) # if it's already present move to the top
        self.store[key] = value # update the value 

        if len(self.store) > self.capacity: 
            self.store.popitem(last = False) # if the no. of nodes are > than capacity pop the last seen element