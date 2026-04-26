"""
LeetCode #237 — Delete Node in a Linked List (Medium→Easy trick) | Linked List
PROBLEM: Delete a node (given only access to that node, not head).
INTUITION: Copy next node's value into current, then skip next.
COMPLEXITY: Time O(1), Space O(1)
"""
class ListNode:
    def __init__(self, val=0, next=None): self.val=val; self.next=next

def delete_node(node):
    node.val = node.next.val
    node.next = node.next.next

if __name__ == "__main__":
    n = ListNode(4, ListNode(5, ListNode(1, ListNode(9))))
    delete_node(n.next)  # delete 5
    v = []; curr = n
    while curr: v.append(curr.val); curr = curr.next
    assert v == [4,1,9]
    print("✓ All tests passed")
