"""
LeetCode #160 — Intersection of Two Linked Lists (Easy) | Linked List
INTUITION: Two pointers. When one reaches end, redirect to other's head.
    They meet at intersection (or both reach None).
COMPLEXITY: Time O(m+n), Space O(1)
"""
class ListNode:
    def __init__(self, val=0, next=None): self.val=val; self.next=next

def get_intersection_node(headA, headB):
    a, b = headA, headB
    while a != b:
        a = a.next if a else headB
        b = b.next if b else headA
    return a

if __name__ == "__main__":
    shared = ListNode(8, ListNode(4, ListNode(5)))
    a = ListNode(4, ListNode(1, shared))
    b = ListNode(5, ListNode(6, ListNode(1, shared)))
    assert get_intersection_node(a, b) == shared
    print("✓ All tests passed")
