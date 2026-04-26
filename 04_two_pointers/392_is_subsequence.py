"""
LeetCode #392 — Is Subsequence (Easy) | Two Pointers
PROBLEM: Is s a subsequence of t?
INTUITION: Walk t, advance s pointer on match.
COMPLEXITY: Time O(n), Space O(1)
"""
def is_subsequence(s, t):
    i = 0
    for c in t:
        if i < len(s) and c == s[i]: i += 1
    return i == len(s)

if __name__ == "__main__":
    assert is_subsequence("abc", "ahbgdc") == True
    assert is_subsequence("axc", "ahbgdc") == False
    print("✓ All tests passed")
