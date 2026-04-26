"""
LeetCode #202 — Happy Number (Easy) | Hash / Floyd's Cycle
PROBLEM: Sum of squares of digits repeatedly. Happy if reaches 1.
INTUITION: Floyd's cycle detection. If fast reaches 1 → happy.
COMPLEXITY: Time O(log n), Space O(1)
"""
def is_happy(n):
    def nxt(num):
        t = 0
        while num: num, d = divmod(num, 10); t += d*d
        return t
    slow = fast = n
    while True:
        slow = nxt(slow); fast = nxt(nxt(fast))
        if fast == 1: return True
        if slow == fast: return False

if __name__ == "__main__":
    assert is_happy(19) == True
    assert is_happy(2) == False
    print("✓ All tests passed")
