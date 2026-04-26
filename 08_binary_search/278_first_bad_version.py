"""
LeetCode #278 — First Bad Version (Easy) | Binary Search
INTUITION: Binary search for leftmost True in isBadVersion.
COMPLEXITY: Time O(log n), Space O(1)
"""
def first_bad_version(n, bad):
    # bad simulates isBadVersion API
    l, r = 1, n
    while l < r:
        mid = (l + r) // 2
        if bad(mid): r = mid
        else: l = mid + 1
    return l

if __name__ == "__main__":
    assert first_bad_version(5, lambda v: v >= 4) == 4
    print("✓ All tests passed")
