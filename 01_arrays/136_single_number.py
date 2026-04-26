"""
LeetCode #136 — Single Number (Easy) | Arrays / Bit
PROBLEM: Every element appears twice except one. Find it.
INTUITION: XOR all elements. Pairs cancel (a^a=0). Result = single.
COMPLEXITY: Time O(n), Space O(1)
"""
def single_number(nums):
    result = 0
    for n in nums: result ^= n
    return result

if __name__ == "__main__":
    assert single_number([2,2,1]) == 1
    assert single_number([4,1,2,1,2]) == 4
    print("✓ All tests passed")
