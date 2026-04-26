"""
LeetCode #496 — Next Greater Element I (Easy) | Stack (Monotonic)
PROBLEM: For each element in nums1, find next greater in nums2.
INTUITION: Monotonic decreasing stack on nums2. Map each element to its next greater.
COMPLEXITY: Time O(m+n), Space O(n)
"""
def next_greater_element(nums1, nums2):
    nge = {}
    stack = []
    for n in nums2:
        while stack and stack[-1] < n:
            nge[stack.pop()] = n
        stack.append(n)
    return [nge.get(n, -1) for n in nums1]

if __name__ == "__main__":
    assert next_greater_element([4,1,2], [1,3,4,2]) == [-1,3,-1]
    print("✓ All tests passed")
