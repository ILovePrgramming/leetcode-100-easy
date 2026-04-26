"""
LeetCode #543 — Diameter of Binary Tree (Easy) | Trees / DFS
INTUITION: At each node, diameter through it = left_height + right_height.
    Track global max. Return height to parent.
COMPLEXITY: Time O(n), Space O(h)
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right

def diameter_of_binary_tree(root):
    res = [0]
    def dfs(node):
        if not node: return 0
        l, r = dfs(node.left), dfs(node.right)
        res[0] = max(res[0], l + r)
        return 1 + max(l, r)
    dfs(root)
    return res[0]

if __name__ == "__main__":
    root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    assert diameter_of_binary_tree(root) == 3
    print("✓ All tests passed")
