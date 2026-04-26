"""
LeetCode #27 — Remove Element (Easy) | Arrays
PROBLEM: Remove all occurrences of val in-place.
INTUITION: Overwrite non-val elements from front.
COMPLEXITY: Time O(n), Space O(1)
"""
def remove_element(nums, val):
    k = 0
    for n in nums:
        if n != val: nums[k] = n; k += 1
    return k

if __name__ == "__main__":
    nums = [3,2,2,3]
    assert remove_element(nums, 3) == 2
    print("✓ All tests passed")
