"""
LeetCode #771 — Jewels and Stones (Easy) | Hash Set
PROBLEM: Count stones that are jewels.
COMPLEXITY: Time O(m+n), Space O(m)
"""
def num_jewels_in_stones(jewels, stones):
    j = set(jewels)
    return sum(s in j for s in stones)

if __name__ == "__main__":
    assert num_jewels_in_stones("aA", "aAAbbbb") == 3
    print("✓ All tests passed")
