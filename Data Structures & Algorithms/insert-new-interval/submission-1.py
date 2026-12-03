class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        results = []

        for i in range(len(intervals)):
            if intervals[i][0] > newInterval[1]:
                results.append(newInterval)
                return results + intervals[i:]
                # end loop early
            elif intervals[i][1] < newInterval[0]:
                results.append(intervals[i])
                # place before
            else:
                newInterval = min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])

        results.append(newInterval)
        return results