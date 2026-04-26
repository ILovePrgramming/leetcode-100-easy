"""
LeetCode #349 — Intersection of Two Arrays (Easy) | Hash Set
PROBLEM: Return unique intersection elements.
INTUITION: Set intersection.
COMPLEXITY: Time O(m+n), Space O(m+n)
"""
def intersection(nums1, nums2):
    return list(set(nums1) & set(nums2))

if __name__ == "__main__":
    assert sorted(intersection([1,2,2,1], [2,2])) == [2]
    print("✓ All tests passed")
