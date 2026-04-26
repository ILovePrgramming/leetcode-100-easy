"""
LeetCode #219 — Contains Duplicate II (Easy) | Hash / Sliding Window
PROBLEM: Duplicate within distance k?
INTUITION: Set as sliding window of size k.
COMPLEXITY: Time O(n), Space O(k)
"""
def contains_nearby_dup(nums, k):
    window = set()
    for i, n in enumerate(nums):
        if n in window: return True
        window.add(n)
        if len(window) > k: window.remove(nums[i-k])
    return False

if __name__ == "__main__":
    assert contains_nearby_dup([1,2,3,1], 3) == True
    assert contains_nearby_dup([1,2,3,1,2,3], 2) == False
    print("✓ All tests passed")
