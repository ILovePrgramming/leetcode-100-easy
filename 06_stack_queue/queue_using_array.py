"""
================================================================
Implement Queue Using Array (Classic Interview) | Queue / Design
================================================================

PROBLEM:
    Implement a queue from scratch using an array with enqueue,
    dequeue, peek, is_empty, and size operations.

INTUITION:
    A queue is FIFO (First In, First Out). Naive approach using a
    list with pop(0) is O(n) because all elements shift. Two better
    approaches:

    1. Circular buffer (fixed-size array) — O(1) all ops
    2. collections.deque — O(1) all ops (doubly linked list)

    Here we implement BOTH:
    - CircularQueue: fixed-size circular array (classic interview answer)
    - ArrayQueue: dynamic using deque (practical Python answer)

CIRCULAR BUFFER APPROACH:
    Use front and rear pointers that wrap around using modulo.
    - enqueue: place at rear, advance rear = (rear+1) % capacity
    - dequeue: read from front, advance front = (front+1) % capacity
    - Distinguish full vs empty by tracking count

COMPLEXITY:
    Time:  O(1) for all operations
    Space: O(n) — the underlying array
================================================================
"""
from collections import deque


class CircularQueue:
    """Fixed-capacity queue using circular array — classic interview version."""

    def __init__(self, capacity: int = 1000):
        self._data = [None] * capacity
        self._capacity = capacity
        self._front = 0
        self._rear = 0
        self._count = 0

    def enqueue(self, val):
        """Add element to rear. O(1)."""
        if self._count == self._capacity:
            raise OverflowError("Queue is full")
        self._data[self._rear] = val
        self._rear = (self._rear + 1) % self._capacity
        self._count += 1

    def dequeue(self):
        """Remove and return front element. O(1)."""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        val = self._data[self._front]
        self._front = (self._front + 1) % self._capacity
        self._count -= 1
        return val

    def peek(self):
        """Return front element without removing. O(1)."""
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._data[self._front]

    def is_empty(self) -> bool:
        return self._count == 0

    def size(self) -> int:
        return self._count


class ArrayQueue:
    """Dynamic queue using deque — practical Python version."""

    def __init__(self):
        self._data = deque()

    def enqueue(self, val):
        """Add element to rear. O(1)."""
        self._data.append(val)

    def dequeue(self):
        """Remove and return front element. O(1)."""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._data.popleft()

    def peek(self):
        """Return front element without removing. O(1)."""
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._data[0]

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def size(self) -> int:
        return len(self._data)


def run_tests(QueueClass, label):
    q = QueueClass() if QueueClass == ArrayQueue else QueueClass(5)

    # Empty queue
    assert q.is_empty() == True
    assert q.size() == 0

    # Enqueue
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    assert q.size() == 3
    assert q.is_empty() == False

    # Peek (doesn't remove)
    assert q.peek() == 10
    assert q.size() == 3

    # Dequeue (FIFO order)
    assert q.dequeue() == 10
    assert q.dequeue() == 20
    assert q.dequeue() == 30
    assert q.is_empty() == True

    # Error on empty
    try:
        q.dequeue()
        assert False
    except IndexError:
        pass

    # Mixed operations (FIFO verified)
    q.enqueue(1)
    q.enqueue(2)
    assert q.dequeue() == 1  # FIFO: 1 came first
    q.enqueue(3)
    assert q.peek() == 2     # 2 is now front
    assert q.size() == 2

    print(f"  ✓ {label} passed")


if __name__ == "__main__":
    run_tests(CircularQueue, "CircularQueue (fixed array)")
    run_tests(ArrayQueue, "ArrayQueue (dynamic deque)")
    print("✓ All tests passed")
