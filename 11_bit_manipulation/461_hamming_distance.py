"""
LeetCode #461 — Hamming Distance (Easy) | Bit
PROBLEM: Number of positions where bits differ between x and y.
INTUITION: XOR gives differing bits. Count set bits of XOR.
COMPLEXITY: Time O(1), Space O(1)
"""
def hamming_distance(x, y):
    xor = x ^ y
    count = 0
    while xor: xor &= xor - 1; count += 1
    return count

if __name__ == "__main__":
    assert hamming_distance(1, 4) == 2
    print("✓ All tests passed")
