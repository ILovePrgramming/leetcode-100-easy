"""
LeetCode #141 — Linked List Cycle (Easy) | Linked List
INTUITION: Floyd's: slow=1 step, fast=2 steps. If they meet → cycle.
COMPLEXITY: Time O(n), Space O(1)
"""
class ListNode:
    def __init__(self, val=0, next=None): self.val=val; self.next=next

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next; fast = fast.next.next
        if slow == fast: return True
    return False

if __name__ == "__main__":
    n1, n2 = ListNode(3), ListNode(2)
    n1.next = n2; n2.next = ListNode(0, ListNode(-4, n2))
    assert has_cycle(n1) == True
    print("✓ All tests passed")
