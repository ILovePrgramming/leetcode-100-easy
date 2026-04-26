"""
LeetCode #203 — Remove Linked List Elements (Easy) | Linked List
INTUITION: Dummy head. Skip nodes matching val.
COMPLEXITY: Time O(n), Space O(1)
"""
class ListNode:
    def __init__(self, val=0, next=None): self.val=val; self.next=next

def remove_elements(head, val):
    dummy = ListNode(0, head); curr = dummy
    while curr.next:
        if curr.next.val == val: curr.next = curr.next.next
        else: curr = curr.next
    return dummy.next

if __name__ == "__main__":
    h = ListNode(1, ListNode(2, ListNode(6, ListNode(3, ListNode(6)))))
    h = remove_elements(h, 6)
    v = []; 
    while h: v.append(h.val); h = h.next
    assert v == [1,2,3]
    print("✓ All tests passed")
