"""
LeetCode #345 — Reverse Vowels of a String (Easy) | Two Pointers
PROBLEM: Reverse only the vowels.
INTUITION: Two pointers, swap vowels only.
COMPLEXITY: Time O(n), Space O(n)
"""
def reverse_vowels(s):
    s = list(s)
    vowels = set('aeiouAEIOU')
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and s[l] not in vowels: l += 1
        while l < r and s[r] not in vowels: r -= 1
        s[l], s[r] = s[r], s[l]; l += 1; r -= 1
    return ''.join(s)

if __name__ == "__main__":
    assert reverse_vowels("hello") == "holle"
    assert reverse_vowels("leetcode") == "leotcede"
    print("✓ All tests passed")
