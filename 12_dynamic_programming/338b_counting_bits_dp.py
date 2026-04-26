"""
LeetCode #746 — Min Cost Climbing Stairs (Easy) | DP
INTUITION: dp[i] = cost[i] + min(dp[i-1], dp[i-2]).
COMPLEXITY: Time O(n), Space O(1)
"""
def min_cost_climbing_stairs(cost):
    a, b = cost[0], cost[1]
    for i in range(2, len(cost)):
        a, b = b, cost[i] + min(a, b)
    return min(a, b)

if __name__ == "__main__":
    assert min_cost_climbing_stairs([10,15,20]) == 15
    print("✓ All tests passed")
