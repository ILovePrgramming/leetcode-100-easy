"""
LeetCode #500 — Keyboard Row (Easy) | Hash Set
PROBLEM: Return words that can be typed using one keyboard row.
COMPLEXITY: Time O(n*m), Space O(1)
"""
def find_words(words):
    rows = [set("qwertyuiop"), set("asdfghjkl"), set("zxcvbnm")]
    return [w for w in words if any(set(w.lower()) <= r for r in rows)]

if __name__ == "__main__":
    assert find_words(["Hello","Alaska","Dad","Peace"]) == ["Alaska","Dad"]
    print("✓ All tests passed")
