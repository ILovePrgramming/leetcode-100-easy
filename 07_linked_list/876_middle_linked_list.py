"""
LeetCode #876 — Middle of the Linked List (Easy) | Linked List
INTUITION: Slow/fast pointers. When fast reaches end, slow is at middle.
COMPLEXITY: Time O(n), Space O(1)
"""
class ListNode:
    def __init__(self, val=0, next=None): self.val=val; self.next=next

def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next; fast = fast.next.next
    return slow

if __name__ == "__main__":
    h = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    assert middle_node(h).val == 3
    print("✓ All tests passed")
