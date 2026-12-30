# 731. My Calendar II
# Difficulty: Medium
# Topic: Segment Tree / Ordered Set (implemented as interval lists)
# Approach: Keep the accepted bookings and the regions already double-booked. A new
#           booking is rejected if it touches any double-booked region; otherwise the
#           overlaps it creates with existing bookings are added to the double list.
# Complexity: O(n) per booking, O(n) space. Python is fine at the 1000-call bound.
# Solved: 2026-12-30
class MyCalendarTwo:

    def __init__(self):
        self.books = []
        self.doubles = []

    def book(self, startTime: int, endTime: int) -> bool:
        for s, e in self.doubles:
            if max(s, startTime) < min(e, endTime):
                return False
        for s, e in self.books:
            lo, hi = max(s, startTime), min(e, endTime)
            if lo < hi:
                self.doubles.append((lo, hi))
        self.books.append((startTime, endTime))
        return True
