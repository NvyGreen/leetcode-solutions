class Solution:
    def removeInterval(self, intervals: list[list[int]], toBeRemoved: list[int]) -> list[list[int]]:
        rmStart, rmEnd = toBeRemoved
        result = []

        for start, end in intervals:
            if end <= rmStart or start >= rmEnd: result.append([start, end])
            else:
                if start < rmStart: result.append([start, rmStart])
                if end > rmEnd: result.append([rmEnd, end])
        
        return result
