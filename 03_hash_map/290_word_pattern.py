"""
LeetCode #290 — Word Pattern (Easy) | Hash Map
PROBLEM: Check if pattern matches word sequence (bijection).
INTUITION: Two maps: pattern→word, word→pattern.
COMPLEXITY: Time O(n), Space O(n)
"""
def word_pattern(pattern, s):
    words = s.split()
    if len(pattern) != len(words): return False
    p2w, w2p = {}, {}
    for p, w in zip(pattern, words):
        if p in p2w and p2w[p] != w: return False
        if w in w2p and w2p[w] != p: return False
        p2w[p] = w; w2p[w] = p
    return True

if __name__ == "__main__":
    assert word_pattern("abba", "dog cat cat dog") == True
    assert word_pattern("abba", "dog cat cat fish") == False
    print("✓ All tests passed")
