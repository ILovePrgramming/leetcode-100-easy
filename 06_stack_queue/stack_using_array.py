"""
================================================================
Implement Stack Using Array (Classic Interview) | Stack / Design
================================================================

PROBLEM:
    Implement a stack from scratch using a Python list (dynamic array)
    with push, pop, peek, is_empty, and size operations.

INTUITION:
    A stack is LIFO (Last In, First Out). A dynamic array (Python list)
    naturally supports this: append to the end for push, pop from the
    end for pop — both O(1) amortized.

    The "top" of the stack is always the last element of the array.

APPROACH:
    - push(val): append to end of internal list → O(1) amortized
    - pop(): remove and return last element → O(1)
      Raise exception if empty.
    - peek(): return last element without removing → O(1)
    - is_empty(): check if list length is 0 → O(1)
    - size(): return list length → O(1)

COMPLEXITY:
    Time:  O(1) amortized for all operations
    Space: O(n) where n = number of elements in stack

WHY ARRAYS WORK:
    Arrays give O(1) access to the last element. Push/pop at the end
    avoids shifting elements (unlike inserting at the front). Python's
    list.append() and list.pop() are O(1) amortized because the
    underlying array doubles in size when full.
================================================================
"""


class Stack:
    def __init__(self):
        """Initialize empty stack backed by a list."""
        self._data = []

    def push(self, val):
        """Push element onto top of stack. O(1) amortized."""
        self._data.append(val)

    def pop(self):
        """Remove and return top element. O(1). Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self):
        """Return top element without removing. O(1)."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._data[-1]

    def is_empty(self) -> bool:
        """Check if stack is empty. O(1)."""
        return len(self._data) == 0

    def size(self) -> int:
        """Return number of elements. O(1)."""
        return len(self._data)

    def __repr__(self):
        return f"Stack({self._data}) ← top"


if __name__ == "__main__":
    s = Stack()

    # Test empty stack
    assert s.is_empty() == True
    assert s.size() == 0

    # Test push
    s.push(10)
    s.push(20)
    s.push(30)
    assert s.size() == 3
    assert s.is_empty() == False

    # Test peek (doesn't remove)
    assert s.peek() == 30
    assert s.size() == 3

    # Test pop (LIFO order)
    assert s.pop() == 30
    assert s.pop() == 20
    assert s.pop() == 10
    assert s.is_empty() == True

    # Test error on empty pop/peek
    try:
        s.pop()
        assert False, "Should have raised"
    except IndexError:
        pass

    try:
        s.peek()
        assert False, "Should have raised"
    except IndexError:
        pass

    # Test mixed operations
    s.push(1)
    s.push(2)
    assert s.pop() == 2
    s.push(3)
    assert s.peek() == 3
    assert s.size() == 2

    print("✓ All tests passed")
