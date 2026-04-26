"""
LeetCode #387 — First Unique Character in String (Easy) | Strings / Hash
PROBLEM: Return index of first non-repeating character, or -1.
INTUITION: Count frequencies, then find first with count 1.
COMPLEXITY: Time O(n), Space O(1)
"""
from collections import Counter
def first_uniq_char(s):
    count = Counter(s)
    for i, c in enumerate(s):
        if count[c] == 1: return i
    return -1

if __name__ == "__main__":
    assert first_uniq_char("leetcode") == 0
    assert first_uniq_char("aabb") == -1
    print("✓ All tests passed")
