"""LeetCode #706 — Design HashMap (Easy) | Design
COMPLEXITY: Amortized O(1)"""
class MyHashMap:
    def __init__(self):
        self.size = 1000
        self.buckets = [[] for _ in range(self.size)]
    def _hash(self, key): return key % self.size
    def put(self, key, value):
        b = self.buckets[self._hash(key)]
        for i, (k, v) in enumerate(b):
            if k == key: b[i] = (key, value); return
        b.append((key, value))
    def get(self, key):
        for k, v in self.buckets[self._hash(key)]:
            if k == key: return v
        return -1
    def remove(self, key):
        b = self.buckets[self._hash(key)]
        for i, (k, v) in enumerate(b):
            if k == key: b.pop(i); return
if __name__ == "__main__":
    hm = MyHashMap(); hm.put(1, 1); hm.put(2, 2)
    assert hm.get(1) == 1; assert hm.get(3) == -1
    hm.put(2, 1); assert hm.get(2) == 1
    print("✓ All tests passed")
