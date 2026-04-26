"""
LeetCode #155 — Min Stack (Easy) | Stack
PROBLEM: Stack with O(1) getMin.
INTUITION: Store (val, current_min) pairs.
COMPLEXITY: Time O(1) all ops, Space O(n)
"""
class MinStack:
    def __init__(self): self.stack = []
    def push(self, val):
        m = min(val, self.stack[-1][1] if self.stack else val)
        self.stack.append((val, m))
    def pop(self): self.stack.pop()
    def top(self): return self.stack[-1][0]
    def getMin(self): return self.stack[-1][1]

if __name__ == "__main__":
    ms = MinStack(); ms.push(-2); ms.push(0); ms.push(-3)
    assert ms.getMin() == -3; ms.pop(); assert ms.getMin() == -2
    print("✓ All tests passed")
