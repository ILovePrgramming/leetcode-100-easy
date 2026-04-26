"""
LeetCode #20 — Valid Parentheses (Easy) | Strings / Stack
PROBLEM: Check if brackets are valid.
INTUITION: Push opens onto stack. On close, check top matches.
COMPLEXITY: Time O(n), Space O(n)
"""
def is_valid(s):
    stack = []
    match = {')':'(', ']':'[', '}':'{'}
    for c in s:
        if c in match:
            if not stack or stack[-1] != match[c]: return False
            stack.pop()
        else: stack.append(c)
    return not stack

if __name__ == "__main__":
    assert is_valid("()[]{}") == True
    assert is_valid("(]") == False
    print("✓ All tests passed")
