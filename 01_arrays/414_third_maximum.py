"""
LeetCode #414 — Third Maximum Number (Easy) | Arrays
PROBLEM: Return third distinct maximum. If doesn't exist, return max.
INTUITION: Track top 3 distinct values.
COMPLEXITY: Time O(n), Space O(1)
"""
def third_max(nums):
    f = s = t = float('-inf')
    for n in nums:
        if n in (f, s, t): continue
        if n > f: f, s, t = n, f, s
        elif n > s: s, t = n, s
        elif n > t: t = n
    return t if t != float('-inf') else f

if __name__ == "__main__":
    assert third_max([3,2,1]) == 1
    assert third_max([1,2]) == 2
    print("✓ All tests passed")
