"""
LeetCode #374 — Guess Number Higher or Lower (Easy) | Binary Search
COMPLEXITY: Time O(log n), Space O(1)
"""
def guess_number(n, pick):
    l, r = 1, n
    while l <= r:
        mid = (l + r) // 2
        g = -1 if mid > pick else (1 if mid < pick else 0)
        if g == 0: return mid
        elif g == -1: r = mid - 1
        else: l = mid + 1

if __name__ == "__main__":
    assert guess_number(10, 6) == 6
    print("✓ All tests passed")
