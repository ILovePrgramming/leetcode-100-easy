"""
LeetCode #217 — Contains Duplicate (Easy) | Arrays
PROBLEM: Return True if any value appears at least twice.
INTUITION: Set for seen values. Return True on first duplicate.
COMPLEXITY: Time O(n), Space O(n)
"""
def contains_duplicate(nums):
    return len(nums) != len(set(nums))

if __name__ == "__main__":
    assert contains_duplicate([1,2,3,1]) == True
    assert contains_duplicate([1,2,3,4]) == False
    print("✓ All tests passed")
