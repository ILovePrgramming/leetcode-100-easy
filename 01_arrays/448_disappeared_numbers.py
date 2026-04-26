"""
LeetCode #448 — Find All Numbers Disappeared in Array (Easy) | Arrays
PROBLEM: Array of n ints in [1,n]. Find missing numbers.
INTUITION: Mark index as negative. Positive indices = missing numbers.
COMPLEXITY: Time O(n), Space O(1)
"""
def find_disappeared_numbers(nums):
    for n in nums:
        idx = abs(n) - 1
        if nums[idx] > 0: nums[idx] = -nums[idx]
    return [i+1 for i in range(len(nums)) if nums[i] > 0]

if __name__ == "__main__":
    assert find_disappeared_numbers([4,3,2,7,8,2,3,1]) == [5,6]
    print("✓ All tests passed")
