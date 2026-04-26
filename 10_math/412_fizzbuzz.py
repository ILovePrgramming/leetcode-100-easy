"""
LeetCode #412 — Fizz Buzz (Easy) | Math
COMPLEXITY: Time O(n), Space O(n)
"""
def fizz_buzz(n):
    res = []
    for i in range(1, n + 1):
        if i % 15 == 0: res.append("FizzBuzz")
        elif i % 3 == 0: res.append("Fizz")
        elif i % 5 == 0: res.append("Buzz")
        else: res.append(str(i))
    return res

if __name__ == "__main__":
    assert fizz_buzz(5) == ["1","2","Fizz","4","Buzz"]
    print("✓ All tests passed")
