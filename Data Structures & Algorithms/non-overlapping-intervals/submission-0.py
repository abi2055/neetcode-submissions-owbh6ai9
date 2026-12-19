class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # sort first would make it easy
        intervals.sort(key=lambda x: x[0])
        prev_end = intervals[0][1]
        remove = 0

        for start, end in intervals[1:]:
            if start < prev_end:
                remove += 1
                prev_end = min(prev_end, end)
            else: 
                prev_end = end

        return remove