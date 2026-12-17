class Solution:
    def findMissingRanges(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        if len(nums) == 0:
            return [[lower, upper]]
        
        ranges = []
        for i in range(len(nums)):
            if i == 0 and nums[i] != lower:
                ranges.append([lower, nums[i] - 1])
            
            if i > 0 and nums[i - 1] + 1 != nums[i]:
                ranges.append([nums[i - 1] + 1, nums[i] - 1])

            if i == len(nums) - 1 and nums[i] != upper:
                ranges.append([nums[i] + 1, upper])

        return ranges
