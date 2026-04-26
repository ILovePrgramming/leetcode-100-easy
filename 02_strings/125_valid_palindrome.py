"""
LeetCode #125 — Valid Palindrome (Easy) | Strings / Two Pointers
PROBLEM: Check if string is palindrome (alphanumeric only, case-insensitive).
INTUITION: Two pointers from ends, skip non-alnum, compare lowercase.
COMPLEXITY: Time O(n), Space O(1)
"""
def is_palindrome(s):
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum(): l += 1
        while l < r and not s[r].isalnum(): r -= 1
        if s[l].lower() != s[r].lower(): return False
        l += 1; r -= 1
    return True

if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama") == True
    assert is_palindrome("race a car") == False
    print("✓ All tests passed")
