"""LeetCode #1528 — Shuffle String (Easy) | Arrays
COMPLEXITY: Time O(n), Space O(n)"""
def restore_string(s, indices):
    res = [''] * len(s)
    for i, idx in enumerate(indices): res[idx] = s[i]
    return ''.join(res)
if __name__ == "__main__":
    assert restore_string("codeleet", [4,5,6,7,0,2,1,3]) == "leetcode"
    print("✓ All tests passed")
