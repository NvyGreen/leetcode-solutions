class Solution:
    def minCost(self, nums: list[int]) -> int:
        n, cnt, result = len(nums), 0, float('inf')
        for i in range(n):
            cnt = cnt + 1 if i > 0 and nums[i] == nums[i - 1] else 1
            if cnt > 1 or 0 < i < n - 1:
                result = min(result, (n - cnt) * nums[i])
        return result
