"""
LeetCode #58 — Length of Last Word (Easy) | Strings
COMPLEXITY: Time O(n), Space O(1)
"""
def length_of_last_word(s):
    return len(s.strip().split()[-1])

if __name__ == "__main__":
    assert length_of_last_word("Hello World") == 5
    assert length_of_last_word("   fly me   to   the moon  ") == 4
    print("✓ All tests passed")
