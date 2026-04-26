"""
LeetCode #977 — Squares of a Sorted Array (Easy) | Two Pointers
PROBLEM: Return sorted squares of a sorted array.
INTUITION: Two pointers from both ends. Larger abs goes to result end.
COMPLEXITY: Time O(n), Space O(n)
"""
def sorted_squares(nums):
    n = len(nums)
    res = [0] * n
    l, r, k = 0, n - 1, n - 1
    while l <= r:
        if abs(nums[l]) > abs(nums[r]):
            res[k] = nums[l] ** 2; l += 1
        else:
            res[k] = nums[r] ** 2; r -= 1
        k -= 1
    return res

if __name__ == "__main__":
    assert sorted_squares([-4,-1,0,3,10]) == [0,1,9,16,100]
    print("✓ All tests passed")
