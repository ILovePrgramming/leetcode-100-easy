"""LeetCode #252 — Meeting Rooms (Easy) | Sorting
PROBLEM: Given intervals, determine if a person can attend all meetings (no overlap).
INTUITION: Sort by start. If any start < prev end, overlap.
COMPLEXITY: Time O(n log n), Space O(1)"""
def can_attend_meetings(intervals):
    intervals.sort()
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i-1][1]: return False
    return True
if __name__ == "__main__":
    assert can_attend_meetings([[0,30],[5,10],[15,20]]) == False
    assert can_attend_meetings([[7,10],[2,4]]) == True
    print("✓ All tests passed")
