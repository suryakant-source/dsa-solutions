# 729. My Calendar I
# Difficulty: Medium
# Topic: Segment Tree / Ordered Set (implemented as a sorted interval list)
# Approach: Keep the bookings sorted by start time. A new booking can go in only if the
#           previous booking ends at or before it starts and the next one starts at or
#           after it ends; insert in place with bisect.
# Complexity: O(log n) search + O(n) insert per booking, O(n) space.
# Solved: 2026-12-30. Python is fine here: the bound is 1000 bookings.
from bisect import bisect_left


class MyCalendar:

    def __init__(self):
        self.starts = []
        self.ends = []

    def book(self, startTime: int, endTime: int) -> bool:
        i = bisect_left(self.starts, startTime)
        if i > 0 and self.ends[i - 1] > startTime:
            return False
        if i < len(self.starts) and endTime > self.starts[i]:
            return False
        self.starts.insert(i, startTime)
        self.ends.insert(i, endTime)
        return True
