"""
================================================================
LeetCode #384 — Shuffle an Array (Medium) | Arrays / Randomization
================================================================

PROBLEM:
    Given an integer array nums, design an algorithm to randomly
    shuffle the array. All permutations must be equally likely.
    Implement reset() to return the original array and shuffle()
    to return a random permutation.

INTUITION:
    Fisher-Yates (Knuth) shuffle. Iterate from end to start. At
    each position i, pick a random index j in [0, i] and swap
    nums[i] with nums[j]. This guarantees every permutation has
    exactly 1/n! probability — each element has equal chance of
    landing at any position.

    Why it works: the first swap places any of n elements at
    position n-1 (probability 1/n). The second places any of
    remaining n-1 at position n-2 (probability 1/(n-1)). And so
    on. Total: 1/n × 1/(n-1) × ... × 1/1 = 1/n!

APPROACH:
    1. Store original array copy on init.
    2. reset(): return copy of original.
    3. shuffle(): iterate i from n-1 down to 0.
       - Pick random j in [0, i].
       - Swap arr[i] and arr[j].
       - Return shuffled array.

COMPLEXITY:
    Time:  O(n) for both shuffle and reset
    Space: O(n) — storing the original copy
================================================================
"""
import random


class Solution:
    def __init__(self, nums: list[int]):
        self.original = nums[:]
        self.arr = nums[:]

    def reset(self) -> list[int]:
        self.arr = self.original[:]
        return self.arr

    def shuffle(self) -> list[int]:
        for i in range(len(self.arr) - 1, 0, -1):
            j = random.randint(0, i)
            self.arr[i], self.arr[j] = self.arr[j], self.arr[i]
        return self.arr


if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5]
    sol = Solution(nums)

    # shuffle should return a permutation of original
    shuffled = sol.shuffle()
    assert sorted(shuffled) == sorted(nums), "Shuffle must contain same elements"

    # reset should return original order
    assert sol.reset() == [1, 2, 3, 4, 5], "Reset must restore original"

    # verify shuffling actually randomizes (run 1000 times, first element shouldn't always be 1)
    first_vals = set()
    for _ in range(1000):
        first_vals.add(sol.shuffle()[0])
    assert len(first_vals) > 1, "Shuffle should produce different orderings"

    print("✓ All tests passed")
