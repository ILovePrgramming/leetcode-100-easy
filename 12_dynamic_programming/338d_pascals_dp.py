"""
LeetCode #1137 — N-th Tribonacci Number (Easy) | DP
INTUITION: T(n) = T(n-1) + T(n-2) + T(n-3). T(0)=0, T(1)=T(2)=1.
COMPLEXITY: Time O(n), Space O(1)
"""
def tribonacci(n):
    if n == 0: return 0
    if n <= 2: return 1
    a, b, c = 0, 1, 1
    for _ in range(3, n + 1): a, b, c = b, c, a + b + c
    return c

if __name__ == "__main__":
    assert tribonacci(4) == 4; assert tribonacci(25) == 1389537
    print("✓ All tests passed")
