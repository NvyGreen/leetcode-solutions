class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        meetings = sorted(intervals)
        for i in range(1, len(meetings)):
            start, end = meetings[i]
            prevStart, prevEnd = meetings[i - 1]

            if prevStart <= start < prevEnd:
                return False
        return True
