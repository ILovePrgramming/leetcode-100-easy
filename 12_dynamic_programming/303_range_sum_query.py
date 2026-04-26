"""
LeetCode #303 — Range Sum Query Immutable (Easy) | DP / Prefix Sum
INTUITION: Prefix sum array. sum(l,r) = prefix[r+1] - prefix[l].
COMPLEXITY: Time O(1) query, O(n) init. Space O(n)
"""
class NumArray:
    def __init__(self, nums):
        self.prefix = [0]
        for n in nums: self.prefix.append(self.prefix[-1] + n)
    def sumRange(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]

if __name__ == "__main__":
    na = NumArray([-2,0,3,-5,2,-1])
    assert na.sumRange(0, 2) == 1
    assert na.sumRange(2, 5) == -1
    print("✓ All tests passed")
