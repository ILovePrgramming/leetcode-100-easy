"""
LeetCode #167 — Two Sum II Sorted (Easy) | Two Pointers
PROBLEM: Sorted array, find two numbers summing to target.
INTUITION: Two pointers from ends. Sum < target → move left. Sum > target → move right.
COMPLEXITY: Time O(n), Space O(1)
"""
def two_sum(numbers, target):
    l, r = 0, len(numbers) - 1
    while l < r:
        s = numbers[l] + numbers[r]
        if s == target: return [l+1, r+1]
        elif s < target: l += 1
        else: r -= 1

if __name__ == "__main__":
    assert two_sum([2,7,11,15], 9) == [1,2]
    print("✓ All tests passed")
