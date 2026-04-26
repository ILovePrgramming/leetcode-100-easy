"""
LeetCode #383 — Ransom Note (Easy) | Strings / Hash
PROBLEM: Can ransomNote be constructed from magazine characters?
INTUITION: Count magazine chars. Check ransom needs <= available.
COMPLEXITY: Time O(m+n), Space O(1)
"""
from collections import Counter
def can_construct(ransom_note, magazine):
    mag_count = Counter(magazine)
    for c in ransom_note:
        if mag_count[c] <= 0: return False
        mag_count[c] -= 1
    return True

if __name__ == "__main__":
    assert can_construct("a", "b") == False
    assert can_construct("aa", "aab") == True
    print("✓ All tests passed")
