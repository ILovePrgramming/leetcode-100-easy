"""
LeetCode #121 — Best Time to Buy and Sell Stock (Easy) | Arrays
PROBLEM: Maximize profit from one buy and sell.
INTUITION: Track min price so far. Profit = current - min.
COMPLEXITY: Time O(n), Space O(1)
"""
def max_profit(prices):
    min_p = float('inf'); max_prof = 0
    for p in prices:
        min_p = min(min_p, p)
        max_prof = max(max_prof, p - min_p)
    return max_prof

if __name__ == "__main__":
    assert max_profit([7,1,5,3,6,4]) == 5
    assert max_profit([7,6,4,3,1]) == 0
    print("✓ All tests passed")
