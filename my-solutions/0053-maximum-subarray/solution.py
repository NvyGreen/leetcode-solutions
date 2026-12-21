class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [0] * n
        dp[-1], maxSum = nums[-1], nums[-1]

        for i in range(n - 2, -1, -1):
            dp[i] = max(nums[i], nums[i] + dp[i + 1])
            maxSum = max(maxSum, dp[i])
        
        return maxSum
