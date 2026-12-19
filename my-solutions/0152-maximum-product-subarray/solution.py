class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        if len(nums) == 0:
            return 0
        
        mx, mn = nums[0], nums[0]
        result = mx

        for i in range(1, len(nums)):
            num = nums[i]
            temp = max(num, mx * num, mn * num)
            mn = min(num, mx * num, mn * num)
            mx = temp
            result = max(mx, result)
        
        return result
