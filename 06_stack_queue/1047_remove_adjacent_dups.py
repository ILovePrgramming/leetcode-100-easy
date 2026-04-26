"""
LeetCode #1047 — Remove All Adjacent Duplicates (Easy) | Stack
PROBLEM: Repeatedly remove adjacent duplicate chars.
INTUITION: Stack: if top == current char → pop. Else push.
COMPLEXITY: Time O(n), Space O(n)
"""
def remove_duplicates(s):
    stack = []
    for c in s:
        if stack and stack[-1] == c: stack.pop()
        else: stack.append(c)
    return ''.join(stack)

if __name__ == "__main__":
    assert remove_duplicates("abbaca") == "ca"
    print("✓ All tests passed")
