"""
LeetCode #268 — Missing Number (Easy) | Bit / Math
INTUITION: expected_sum - actual_sum = missing.
COMPLEXITY: Time O(n), Space O(1)
"""
def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)

if __name__ == "__main__":
    assert missing_number([3,0,1]) == 2
    print("✓ All tests passed")
