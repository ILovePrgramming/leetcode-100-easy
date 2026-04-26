"""
LeetCode #198 — House Robber (Easy→Medium classic) | DP
INTUITION: dp[i] = max(skip=dp[i-1], rob=dp[i-2]+nums[i]).
COMPLEXITY: Time O(n), Space O(1)
"""
def rob(nums):
    if len(nums) <= 2: return max(nums) if nums else 0
    a, b = nums[0], max(nums[0], nums[1])
    for i in range(2, len(nums)):
        a, b = b, max(b, a + nums[i])
    return b

if __name__ == "__main__":
    assert rob([1,2,3,1]) == 4
    print("✓ All tests passed")
