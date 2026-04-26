"""
LeetCode #66 — Plus One (Easy) | Arrays
PROBLEM: Increment large integer represented as digit array.
INTUITION: Walk from last digit. If <9 increment, else carry.
COMPLEXITY: Time O(n), Space O(1)
"""
def plus_one(digits):
    for i in range(len(digits)-1, -1, -1):
        if digits[i] < 9: digits[i] += 1; return digits
        digits[i] = 0
    return [1] + digits

if __name__ == "__main__":
    assert plus_one([1,2,3]) == [1,2,4]
    assert plus_one([9,9,9]) == [1,0,0,0]
    print("✓ All tests passed")
