"""
LeetCode #83 — Remove Duplicates from Sorted List (Easy) | Linked List
INTUITION: If curr.val == curr.next.val → skip next. Else advance.
COMPLEXITY: Time O(n), Space O(1)
"""
class ListNode:
    def __init__(self, val=0, next=None): self.val=val; self.next=next

def delete_duplicates(head):
    curr = head
    while curr and curr.next:
        if curr.val == curr.next.val: curr.next = curr.next.next
        else: curr = curr.next
    return head

if __name__ == "__main__":
    h = ListNode(1, ListNode(1, ListNode(2)))
    h = delete_duplicates(h)
    v = []; 
    while h: v.append(h.val); h = h.next
    assert v == [1,2]
    print("✓ All tests passed")
