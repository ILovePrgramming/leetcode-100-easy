"""
LeetCode #617 — Merge Two Binary Trees (Easy) | Trees / DFS
INTUITION: Add values at each position. Recurse on children.
COMPLEXITY: Time O(n), Space O(h)
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right

def merge_trees(t1, t2):
    if not t1: return t2
    if not t2: return t1
    return TreeNode(t1.val + t2.val, merge_trees(t1.left, t2.left), merge_trees(t1.right, t2.right))

if __name__ == "__main__":
    a = TreeNode(1, TreeNode(3, TreeNode(5)), TreeNode(2))
    b = TreeNode(2, TreeNode(1, None, TreeNode(4)), TreeNode(3, None, TreeNode(7)))
    m = merge_trees(a, b)
    assert m.val == 3 and m.left.val == 4
    print("✓ All tests passed")
