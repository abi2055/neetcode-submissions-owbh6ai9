"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # sort first and then compare end values with start 
        # values to check for overlap
        # whenever an interval has an overlap 
        # increase room count by 1
        # the end solution would be += 1   

        # a heap solution makes more sense here
        intervals.sort(key=lambda x: x.start)
        rooms = []

        for interval in intervals:
            if rooms and rooms[0] <= interval.start:
                heapq.heappop(rooms)
            heapq.heappush(rooms, interval.end)

        return len(rooms)