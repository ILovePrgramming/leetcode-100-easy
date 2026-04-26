"""
LeetCode #350 — Intersection of Two Arrays II (Easy) | Hash Map
PROBLEM: Return intersection with duplicates.
INTUITION: Counter of smaller, iterate larger collecting matches.
COMPLEXITY: Time O(m+n), Space O(min(m,n))
"""
from collections import Counter
def intersect(nums1, nums2):
    c = Counter(nums1)
    res = []
    for n in nums2:
        if c[n] > 0: res.append(n); c[n] -= 1
    return res

if __name__ == "__main__":
    assert sorted(intersect([1,2,2,1], [2,2])) == [2,2]
    print("✓ All tests passed")
