"""
LeetCode #344 — Reverse String (Easy) | Strings
PROBLEM: Reverse in-place.
INTUITION: Two pointers swap from both ends.
COMPLEXITY: Time O(n), Space O(1)
"""
def reverse_string(s):
    l, r = 0, len(s) - 1
    while l < r:
        s[l], s[r] = s[r], s[l]
        l += 1; r -= 1

if __name__ == "__main__":
    s = ["h","e","l","l","o"]; reverse_string(s)
    assert s == ["o","l","l","e","h"]
    print("✓ All tests passed")
