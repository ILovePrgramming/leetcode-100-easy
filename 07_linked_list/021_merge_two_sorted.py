"""
LeetCode #21 — Merge Two Sorted Lists (Easy) | Linked List
INTUITION: Dummy node. Compare heads, attach smaller.
COMPLEXITY: Time O(n+m), Space O(1)
"""
class ListNode:
    def __init__(self, val=0, next=None): self.val=val; self.next=next

def merge_two_lists(l1, l2):
    dummy = ListNode(); curr = dummy
    while l1 and l2:
        if l1.val <= l2.val: curr.next = l1; l1 = l1.next
        else: curr.next = l2; l2 = l2.next
        curr = curr.next
    curr.next = l1 or l2
    return dummy.next

if __name__ == "__main__":
    a = ListNode(1, ListNode(2, ListNode(4)))
    b = ListNode(1, ListNode(3, ListNode(4)))
    r = merge_two_lists(a, b)
    v = []; 
    while r: v.append(r.val); r = r.next
    assert v == [1,1,2,3,4,4]
    print("✓ All tests passed")
