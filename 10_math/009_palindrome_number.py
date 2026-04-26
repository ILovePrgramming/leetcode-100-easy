"""
LeetCode #9 — Palindrome Number (Easy) | Math
INTUITION: Reverse half the number. Compare halves.
COMPLEXITY: Time O(log n), Space O(1)
"""
def is_palindrome(x):
    if x < 0 or (x % 10 == 0 and x != 0): return False
    rev = 0
    while x > rev: rev = rev * 10 + x % 10; x //= 10
    return x == rev or x == rev // 10

if __name__ == "__main__":
    assert is_palindrome(121) == True
    assert is_palindrome(-121) == False
    assert is_palindrome(10) == False
    print("✓ All tests passed")
