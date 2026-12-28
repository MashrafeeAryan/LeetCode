class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        """
        U:
        - merge intervals and return it
        P:
        1. sort them uing first value
        2. loop intervls
        3. curr = 1, prev = 0
        4. curr[0] <= prev[1]
        5. [prev[0], max(curr[1], prev[1])]
        I:
        R:
        E:

        """
        if len(intervals) <=1:
            return intervals
        intervals.sort(key=lambda interval:interval[0])
        result = []
        prev = intervals[0]
        for i in range(1, len(intervals)):
            curr = intervals[i]
            if curr[0] <= prev[1]:
                new_interval = [prev[0], max(curr[1], prev[1])]
                prev = new_interval
            else:
                result.append(prev)
                prev = curr
        result.append(prev)
        return result