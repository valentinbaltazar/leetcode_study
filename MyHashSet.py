# Example 1: Implement a basic HashSet without using set()
class MyHashSet:
    """
    Implement a HashSet using only lists.
    
    Methods:
    - add(key): Insert key
    - remove(key): Remove key if present
    - contains(key): Return True if key exists
    
    Use chaining for collision resolution.
    """
    def __init__(self):
        self.size = 1000
        self.buckets = [[] for _ in range(self.size)]
    
    def add(self, key):
        idx = key % self.size
        self.buckets[idx].append(key)
    
    def remove(self, key):
        idx = key % self.size
        self.buckets[idx].remove(key)
    
    def contains(self, key):
        idx = key % self.size
        return key in self.buckets[idx]

# Test yourself:
hs = MyHashSet()
hs.add(1)
hs.add(2)
print(hs.contains(1))  # True
print(hs.contains(3))  # False
hs.add(2)
print(hs.contains(2))  # True
hs.remove(2)
print(hs.contains(2))  # False