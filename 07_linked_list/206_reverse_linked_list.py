"""
LeetCode #206 — Reverse Linked List (Easy) | Linked List
INTUITION: Iterate, reversing each pointer. prev→curr→next.
COMPLEXITY: Time O(n), Space O(1)
"""
class ListNode:
    def __init__(self, val=0, next=None): self.val=val; self.next=next

def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next; curr.next = prev; prev = curr; curr = nxt
    return prev

if __name__ == "__main__":
    h = ListNode(1, ListNode(2, ListNode(3)))
    r = reverse_list(h)
    v = []; 
    while r: v.append(r.val); r = r.next
    assert v == [3,2,1]
    print("✓ All tests passed")
