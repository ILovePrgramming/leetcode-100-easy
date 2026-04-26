"""
LeetCode #232 — Implement Queue using Stacks (Easy) | Design
INTUITION: Two stacks. Lazy transfer from s1 to s2 on pop/peek.
COMPLEXITY: Amortized O(1) all ops
"""
class MyQueue:
    def __init__(self): self.s1 = []; self.s2 = []
    def push(self, x): self.s1.append(x)
    def _xfer(self):
        if not self.s2:
            while self.s1: self.s2.append(self.s1.pop())
    def pop(self): self._xfer(); return self.s2.pop()
    def peek(self): self._xfer(); return self.s2[-1]
    def empty(self): return not self.s1 and not self.s2

if __name__ == "__main__":
    q = MyQueue(); q.push(1); q.push(2)
    assert q.peek() == 1; assert q.pop() == 1
    print("✓ All tests passed")
