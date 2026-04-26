"""
LeetCode #409 — Longest Palindrome (Easy) | Strings / Hash
PROBLEM: Given a string, find length of longest palindrome you can build.
INTUITION: Count pairs. Each pair of chars contributes 2. At most 1 odd center.
COMPLEXITY: Time O(n), Space O(1)
"""
from collections import Counter
def longest_palindrome(s):
    counts = Counter(s)
    length = 0
    odd_found = False
    for c in counts.values():
        length += c // 2 * 2
        if c % 2 == 1: odd_found = True
    return length + (1 if odd_found else 0)

if __name__ == "__main__":
    assert longest_palindrome("abccccdd") == 7
    print("✓ All tests passed")
