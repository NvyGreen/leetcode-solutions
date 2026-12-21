class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        prevStart, prevEnd = intervals[0]
        merged = [[prevStart, prevEnd]]
        print(intervals)

        for i in range(1, len(intervals)):
            start, end = intervals[i]
            if prevStart <= start <= prevEnd:
                prevStart = min(start, prevStart)
                prevEnd = max(end, prevEnd)
                merged[-1] = [prevStart, prevEnd]
            else:
                merged.append([start, end])
                prevStart, prevEnd = merged[-1]
        
        return merged

