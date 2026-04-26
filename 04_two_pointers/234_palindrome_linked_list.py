"""
LeetCode #234 — Palindrome Linked List (Easy) | Two Pointers
PROBLEM: Check if linked list is palindrome.
INTUITION: Find middle, reverse 2nd half, compare both halves.
COMPLEXITY: Time O(n), Space O(1)
"""
class ListNode:
    def __init__(self, val=0, next=None):
        self.val=val; self.next=next

def is_palindrome(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next; fast = fast.next.next
    prev = None
    while slow:
        nxt = slow.next; slow.next = prev; prev = slow; slow = nxt
    while prev:
        if head.val != prev.val: return False
        head = head.next; prev = prev.next
    return True

if __name__ == "__main__":
    h = ListNode(1, ListNode(2, ListNode(2, ListNode(1))))
    assert is_palindrome(h) == True
    print("✓ All tests passed")
