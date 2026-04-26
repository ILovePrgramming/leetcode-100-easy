"""
LeetCode #225 — Implement Stack using Queues (Easy) | Design
INTUITION: On push, rotate queue so newest is at front.
COMPLEXITY: Time O(n) push, O(1) pop
"""
from collections import deque
class MyStack:
    def __init__(self): self.q = deque()
    def push(self, x):
        self.q.append(x)
        for _ in range(len(self.q) - 1): self.q.append(self.q.popleft())
    def pop(self): return self.q.popleft()
    def top(self): return self.q[0]
    def empty(self): return not self.q

if __name__ == "__main__":
    s = MyStack(); s.push(1); s.push(2)
    assert s.top() == 2; assert s.pop() == 2
    print("✓ All tests passed")
