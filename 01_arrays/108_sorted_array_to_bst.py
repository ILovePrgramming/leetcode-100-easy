"""
LeetCode #108 — Convert Sorted Array to BST (Easy) | Arrays / Trees
PROBLEM: Convert sorted array to height-balanced BST.
INTUITION: Middle element = root. Recurse on left/right halves.
COMPLEXITY: Time O(n), Space O(log n)
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right

def sorted_array_to_bst(nums):
    if not nums: return None
    mid = len(nums) // 2
    return TreeNode(nums[mid], sorted_array_to_bst(nums[:mid]), sorted_array_to_bst(nums[mid+1:]))

if __name__ == "__main__":
    root = sorted_array_to_bst([-10,-3,0,5,9])
    assert root.val == 0
    print("✓ All tests passed")
