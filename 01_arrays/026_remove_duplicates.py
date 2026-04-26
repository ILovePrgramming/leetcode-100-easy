"""
LeetCode #26 — Remove Duplicates from Sorted Array (Easy) | Arrays
PROBLEM: Remove duplicates in-place. Return new length.
INTUITION: Slow pointer marks write position, fast scans for new values.
COMPLEXITY: Time O(n), Space O(1)
"""
def remove_duplicates(nums):
    if not nums: return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1

if __name__ == "__main__":
    nums = [0,0,1,1,1,2,2,3,3,4]
    assert remove_duplicates(nums) == 5
    print("✓ All tests passed")
