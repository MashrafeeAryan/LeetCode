class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
    # result array = []

        result = []

        for i in range(len(intervals)):
            curr = intervals[i]
            if curr[1] < newInterval[0]:
                result.append(curr)
            elif newInterval[1] >= curr[0]:
                start = min(newInterval[0], curr[0])
                end = max(newInterval[1], curr[1])
                newInterval = [start, end]
            else:
                result.append(newInterval)
                result.extend(intervals[i:])
                return result
        result.append(newInterval)
        return result
                
