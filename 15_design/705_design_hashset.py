"""LeetCode #705 — Design HashSet (Easy) | Design
INTUITION: Use buckets (list of lists) with simple hash function.
COMPLEXITY: Amortized O(1)"""
class MyHashSet:
    def __init__(self):
        self.size = 1000
        self.buckets = [[] for _ in range(self.size)]
    def _hash(self, key): return key % self.size
    def add(self, key):
        b = self.buckets[self._hash(key)]
        if key not in b: b.append(key)
    def remove(self, key):
        b = self.buckets[self._hash(key)]
        if key in b: b.remove(key)
    def contains(self, key):
        return key in self.buckets[self._hash(key)]
if __name__ == "__main__":
    hs = MyHashSet(); hs.add(1); hs.add(2)
    assert hs.contains(1) == True; assert hs.contains(3) == False
    hs.remove(1); assert hs.contains(1) == False
    print("✓ All tests passed")
