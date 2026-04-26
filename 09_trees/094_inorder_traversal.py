"""
LeetCode #94 — Binary Tree Inorder Traversal (Easy) | Trees
INTUITION: Iterative: stack, push all lefts, pop, go right.
COMPLEXITY: Time O(n), Space O(h)
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right

def inorder_traversal(root):
    res, stack, curr = [], [], root
    while stack or curr:
        while curr: stack.append(curr); curr = curr.left
        curr = stack.pop(); res.append(curr.val); curr = curr.right
    return res

if __name__ == "__main__":
    root = TreeNode(1, None, TreeNode(2, TreeNode(3)))
    assert inorder_traversal(root) == [1,3,2]
    print("✓ All tests passed")
