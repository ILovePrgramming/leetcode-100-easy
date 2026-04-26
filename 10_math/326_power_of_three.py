"""
LeetCode #326 — Power of Three (Easy) | Math
COMPLEXITY: Time O(log n), Space O(1)
"""
def is_power_of_three(n):
    if n <= 0: return False
    while n % 3 == 0: n //= 3
    return n == 1

if __name__ == "__main__":
    assert is_power_of_three(27) == True
    assert is_power_of_three(0) == False
    print("✓ All tests passed")
