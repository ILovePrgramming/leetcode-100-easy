"""
LeetCode #744 — Find Smallest Letter Greater Than Target (Easy) | Binary Search
COMPLEXITY: Time O(log n), Space O(1)
"""
def next_greatest_letter(letters, target):
    l, r = 0, len(letters) - 1
    if target >= letters[-1]: return letters[0]
    while l < r:
        mid = (l + r) // 2
        if letters[mid] <= target: l = mid + 1
        else: r = mid
    return letters[l]

if __name__ == "__main__":
    assert next_greatest_letter(["c","f","j"], "a") == "c"
    assert next_greatest_letter(["c","f","j"], "c") == "f"
    print("✓ All tests passed")
