"""
LeetCode #53 — Maximum Subarray (Easy→Medium classic) | DP / Kadane's
INTUITION: Extend or restart. cur = max(num, cur + num). Track global max.
COMPLEXITY: Time O(n), Space O(1)
"""
def max_sub_array(nums):
    cur = best = nums[0]
    for n in nums[1:]:
        cur = max(n, cur + n)
        best = max(best, cur)
    return best

if __name__ == "__main__":
    assert max_sub_array([-2,1,-3,4,-1,2,1,-5,4]) == 6
    print("✓ All tests passed")
