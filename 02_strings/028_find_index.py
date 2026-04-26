"""
LeetCode #28 — Find Index of First Occurrence (Easy) | Strings
COMPLEXITY: Time O(n*m), Space O(1)
"""
def str_str(haystack, needle):
    return haystack.find(needle)

if __name__ == "__main__":
    assert str_str("sadbutsad", "sad") == 0
    assert str_str("leetcode", "leeto") == -1
    print("✓ All tests passed")
