"""
LeetCode #172 — Factorial Trailing Zeroes (Medium→Easy Math) | Math
INTUITION: Count factors of 5. n//5 + n//25 + n//125 + ...
COMPLEXITY: Time O(log n), Space O(1)
"""
def trailing_zeroes(n):
    count = 0
    while n >= 5: n //= 5; count += n
    return count

if __name__ == "__main__":
    assert trailing_zeroes(5) == 1; assert trailing_zeroes(25) == 6
    print("✓ All tests passed")
