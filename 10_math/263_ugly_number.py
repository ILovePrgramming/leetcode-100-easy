"""
LeetCode #263 — Ugly Number (Easy) | Math
PROBLEM: Check if n's only prime factors are 2, 3, 5.
INTUITION: Divide out 2, 3, 5 repeatedly. If result is 1, ugly.
COMPLEXITY: Time O(log n), Space O(1)
"""
def is_ugly(n):
    if n <= 0: return False
    for p in [2, 3, 5]:
        while n % p == 0: n //= p
    return n == 1

if __name__ == "__main__":
    assert is_ugly(6) == True
    assert is_ugly(14) == False
    print("✓ All tests passed")
