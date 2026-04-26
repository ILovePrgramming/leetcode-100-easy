"""LeetCode #918 — Maximum Subarray Sum (variant: Circular consideration)
Simpler version: LeetCode #643 — Maximum Average Subarray I (Easy) | Sliding Window
PROBLEM: Find contiguous subarray of length k with max average.
COMPLEXITY: Time O(n), Space O(1)"""
def find_max_average(nums, k):
    s = sum(nums[:k])
    best = s
    for i in range(k, len(nums)):
        s += nums[i] - nums[i - k]
        best = max(best, s)
    return best / k
if __name__ == "__main__":
    assert abs(find_max_average([1,12,-5,-6,50,3], 4) - 12.75) < 1e-9
    print("✓ All tests passed")
