"""
LeetCode #205 — Isomorphic Strings (Easy) | Strings / Hash
PROBLEM: Check if s and t are isomorphic (1-to-1 char mapping).
INTUITION: Two maps: s→t and t→s. If either conflicts, False.
COMPLEXITY: Time O(n), Space O(1)
"""
def is_isomorphic(s, t):
    s2t, t2s = {}, {}
    for a, b in zip(s, t):
        if a in s2t and s2t[a] != b: return False
        if b in t2s and t2s[b] != a: return False
        s2t[a] = b; t2s[b] = a
    return True

if __name__ == "__main__":
    assert is_isomorphic("egg", "add") == True
    assert is_isomorphic("foo", "bar") == False
    print("✓ All tests passed")
