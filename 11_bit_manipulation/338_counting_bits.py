"""
LeetCode #338 — Counting Bits (Easy) | Bit / DP
INTUITION: dp[i] = dp[i >> 1] + (i & 1).
COMPLEXITY: Time O(n), Space O(n)
"""
def count_bits(n):
    dp = [0] * (n + 1)
    for i in range(1, n + 1): dp[i] = dp[i >> 1] + (i & 1)
    return dp

if __name__ == "__main__":
    assert count_bits(5) == [0,1,1,2,1,2]
    print("✓ All tests passed")
