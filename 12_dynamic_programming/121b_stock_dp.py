"""
LeetCode #392 — Is Subsequence (Easy) | DP / Two Pointers
(Already covered in two pointers — this is the DP perspective)
INTUITION: dp[i][j] = is s[0:i] subseq of t[0:j]? But greedy two-pointer is simpler.
"""
def is_subsequence(s, t):
    i = 0
    for c in t:
        if i < len(s) and c == s[i]: i += 1
    return i == len(s)

if __name__ == "__main__":
    assert is_subsequence("abc", "ahbgdc") == True
    print("✓ All tests passed")
