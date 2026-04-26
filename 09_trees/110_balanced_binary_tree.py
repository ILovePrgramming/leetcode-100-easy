"""
LeetCode #110 — Balanced Binary Tree (Easy) | Trees / DFS
INTUITION: Bottom-up check. Return height or -1 if unbalanced.
COMPLEXITY: Time O(n), Space O(h)
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right

def is_balanced(root):
    def height(node):
        if not node: return 0
        lh, rh = height(node.left), height(node.right)
        if lh == -1 or rh == -1 or abs(lh - rh) > 1: return -1
        return 1 + max(lh, rh)
    return height(root) != -1

if __name__ == "__main__":
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert is_balanced(root) == True
    print("✓ All tests passed")
