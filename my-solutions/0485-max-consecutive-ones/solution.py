class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        streak, maxStreak = 0, 0
        for num in nums:
            if num == 1:
                streak += 1
            else:
                maxStreak = max(maxStreak, streak)
                streak = 0
        
        return max(maxStreak, streak)
