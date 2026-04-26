"""
LeetCode #509 — Fibonacci Number (Easy) | DP
COMPLEXITY: Time O(n), Space O(1)
"""
def fib(n):
    if n <= 1: return n
    a, b = 0, 1
    for _ in range(2, n + 1): a, b = b, a + b
    return b

if __name__ == "__main__":
    assert fib(4) == 3; assert fib(10) == 55
    print("✓ All tests passed")
