"""
LeetCode #69 — Sqrt(x) (Easy) | Binary Search / Math
INTUITION: Binary search for largest mid where mid*mid <= x.
COMPLEXITY: Time O(log x), Space O(1)
"""
def my_sqrt(x):
    l, r = 0, x
    while l <= r:
        mid = (l + r) // 2
        if mid * mid <= x: l = mid + 1
        else: r = mid - 1
    return r

if __name__ == "__main__":
    assert my_sqrt(4) == 2; assert my_sqrt(8) == 2
    print("✓ All tests passed")
