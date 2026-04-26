"""
LeetCode #1 — Two Sum (Easy) | Arrays & Hash Map
PROBLEM: Given array nums and target, return indices of two numbers that add up to target.
INTUITION: Hash map stores seen values. For each num, check if (target-num) exists.
COMPLEXITY: Time O(n), Space O(n)
"""
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        comp = target - n
        if comp in seen: return [seen[comp], i]
        seen[n] = i

if __name__ == "__main__":
    assert two_sum([2,7,11,15], 9) == [0,1]
    assert two_sum([3,2,4], 6) == [1,2]
    print("✓ All tests passed")
