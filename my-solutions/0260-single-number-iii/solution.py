class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        mask = 0
        for num in nums: mask ^= num

        x, diff = 0, mask & (-mask)
        for num in nums:
            if num & diff: x ^= num
        
        return [x, mask^x]
