"""
LeetCode #367 — Valid Perfect Square (Easy) | Binary Search
COMPLEXITY: Time O(log n), Space O(1)
"""
def is_perfect_square(num):
    l, r = 1, num
    while l <= r:
        mid = (l + r) // 2
        sq = mid * mid
        if sq == num: return True
        elif sq < num: l = mid + 1
        else: r = mid - 1
    return False

if __name__ == "__main__":
    assert is_perfect_square(16) == True
    assert is_perfect_square(14) == False
    print("✓ All tests passed")
