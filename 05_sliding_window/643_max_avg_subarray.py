"""LeetCode #1_extra — Running Sum of 1d Array (#1480) (Easy) | Prefix Sum
COMPLEXITY: Time O(n), Space O(1)"""
def running_sum(nums):
    for i in range(1, len(nums)): nums[i] += nums[i-1]
    return nums
if __name__ == "__main__":
    assert running_sum([1,2,3,4]) == [1,3,6,10]
    print("✓ All tests passed")
