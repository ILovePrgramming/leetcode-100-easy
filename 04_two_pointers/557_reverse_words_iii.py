"""
LeetCode #557 — Reverse Words in a String III (Easy) | Strings
PROBLEM: Reverse each word while preserving whitespace.
COMPLEXITY: Time O(n), Space O(n)
"""
def reverse_words(s):
    return ' '.join(word[::-1] for word in s.split())

if __name__ == "__main__":
    assert reverse_words("Let's take LeetCode contest") == "s'teL ekat edoCteeL tsetnoc"
    print("✓ All tests passed")
