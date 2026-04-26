"""
LeetCode #169 — Majority Element (Easy) | Arrays
PROBLEM: Find element appearing more than n/2 times.
INTUITION: Boyer-Moore Voting. Maintain candidate + count. Majority survives.
COMPLEXITY: Time O(n), Space O(1)
"""
def majority_element(nums):
    candidate = count = 0
    for n in nums:
        if count == 0: candidate = n
        count += 1 if n == candidate else -1
    return candidate

if __name__ == "__main__":
    assert majority_element([3,2,3]) == 3
    print("✓ All tests passed")
