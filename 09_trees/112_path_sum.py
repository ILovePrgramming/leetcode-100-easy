"""
LeetCode #112 — Path Sum (Easy) | Trees / DFS
INTUITION: Subtract node value. At leaf check if remaining == 0.
COMPLEXITY: Time O(n), Space O(h)
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right

def has_path_sum(root, target):
    if not root: return False
    target -= root.val
    if not root.left and not root.right: return target == 0
    return has_path_sum(root.left, target) or has_path_sum(root.right, target)

if __name__ == "__main__":
    root = TreeNode(5, TreeNode(4, TreeNode(11, TreeNode(7), TreeNode(2))), TreeNode(8))
    assert has_path_sum(root, 22) == True
    print("✓ All tests passed")
