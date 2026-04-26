"""
LeetCode #242 — Valid Anagram (Easy) | Strings / Hash
PROBLEM: Check if t is anagram of s.
INTUITION: Compare character frequency counts.
COMPLEXITY: Time O(n), Space O(1)
"""
from collections import Counter
def is_anagram(s, t):
    return Counter(s) == Counter(t)

if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") == True
    assert is_anagram("rat", "car") == False
    print("✓ All tests passed")
