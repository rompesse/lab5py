import itertools
import time

class MyHashTable:
    _DELETED = object()
    def __init__(self, capacity = 11):
        self.capacity = capacity
        self.items = [()] * capacity
        self.size = 0

    def get_index(self, key):
        def fst_hash() -> int:
            return hash(key) % self.capacity
        def snd_hash() -> int:
            return 1 + (hash(key) % (self.capacity - 1))
        for i in itertools.count():
            index = (fst_hash() + (i * snd_hash())) % self.capacity
            yield index
            i += 1
            
    def put(self, key, value):
        for i in self.get_index(key):
            if self.items[i] == () or self.items[i] == self._DELETED:
                self.items[i] = (key, value)
                self.size += 1
                if self.size / self.capacity > 0.7:
                    self.increase()
                return
            elif (self.items[i] != () 
                  and self.items[i][0] == key):
                self.items[i] = (key, value)
                return
            
    def get(self, key):
        for i in self.get_index(key):
            if (self.items[i] != ()
                and self.items[i] is not self._DELETED
                and self.items[i][0] == key):
                return self.items[i][1]
            elif self.items[i] == ():
                return None
            
    def __len__(self):
        return self.size
    
    def increase(self):
        old_cap = self.capacity
        self.capacity *= 2
        new_items = [()] * self.capacity
        for i in range(old_cap):
            if self.items[i] == () or self.items[i] is self._DELETED:
                continue
            for k in self.get_index(self.items[i][0]):
                if new_items[k] == ():
                    new_items[k] = self.items[i]
                    break
        self.items = new_items
        
    def remove(self, key):
        for i in self.get_index(key):
            if (self.items[i] != ()
                and self.items[i][0] == key):
                self.items[i] = self._DELETED
                self.size -= 1
                return
            
    def __setitem__(self, index, value):
        self.put(index, value)

    def __getitem__(self, key):
        return self.get(key)
    
    def __iter__(self):
        for item in self.items:
            if item != () and item is not self._DELETED:
                yield item[0]

    def pairs(self):
        for item in self.items:
            if item != () and item is not self._DELETED:
                yield item