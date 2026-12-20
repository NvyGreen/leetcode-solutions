class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        complement = {}
        for i in range(len(nums)):
            if nums[i] in complement:
                return [complement[nums[i]], i]
            complement[target - nums[i]] = i
        return [-1, -1]
