"""
LeetCode #283 — Move Zeroes (Easy) | Arrays
PROBLEM: Move all 0s to end, maintain order of non-zero elements.
INTUITION: Write non-zeros from front, fill rest with 0.
COMPLEXITY: Time O(n), Space O(1)
"""
def move_zeroes(nums):
    k = 0
    for n in nums:
        if n: nums[k] = n; k += 1
    while k < len(nums): nums[k] = 0; k += 1

if __name__ == "__main__":
    nums = [0,1,0,3,12]; move_zeroes(nums)
    assert nums == [1,3,12,0,0]
    print("✓ All tests passed")
