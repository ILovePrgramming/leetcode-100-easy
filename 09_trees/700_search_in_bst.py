"""
LeetCode #700 — Search in a Binary Search Tree (Easy) | Trees
INTUITION: BST property: go left if target < val, right if target > val.
COMPLEXITY: Time O(h), Space O(h)
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right

def search_bst(root, val):
    if not root or root.val == val: return root
    return search_bst(root.left, val) if val < root.val else search_bst(root.right, val)

if __name__ == "__main__":
    root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(7))
    assert search_bst(root, 2).val == 2
    assert search_bst(root, 5) is None
    print("✓ All tests passed")
