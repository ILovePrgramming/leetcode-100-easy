"""
LeetCode #35 — Search Insert Position (Easy) | Binary Search
PROBLEM: Find target or insertion point in sorted array.
INTUITION: Binary search. If not found, l = insertion point.
COMPLEXITY: Time O(log n), Space O(1)
"""
def search_insert(nums, target):
    l, r = 0, len(nums) - 1
    while l <= r:
        mid = (l + r) // 2
        if nums[mid] == target: return mid
        elif nums[mid] < target: l = mid + 1
        else: r = mid - 1
    return l

if __name__ == "__main__":
    assert search_insert([1,3,5,6], 5) == 2
    assert search_insert([1,3,5,6], 2) == 1
    print("✓ All tests passed")
