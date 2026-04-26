"""
LeetCode #14 — Longest Common Prefix (Easy) | Strings
PROBLEM: Find longest common prefix among array of strings.
INTUITION: Compare chars at each position across all strings.
COMPLEXITY: Time O(S total chars), Space O(1)
"""
def longest_common_prefix(strs):
    if not strs: return ""
    for i in range(len(strs[0])):
        for s in strs[1:]:
            if i >= len(s) or s[i] != strs[0][i]: return strs[0][:i]
    return strs[0]

if __name__ == "__main__":
    assert longest_common_prefix(["flower","flow","flight"]) == "fl"
    assert longest_common_prefix(["dog","racecar","car"]) == ""
    print("✓ All tests passed")
