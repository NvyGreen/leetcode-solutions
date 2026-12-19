class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 0
        minIndex, minAvgDiff = -1, float('inf')
        forthSum, forthCnt, backSum, backCnt = nums[0], 1, sum(nums) - nums[0], len(nums) - 1

        for i in range(len(nums)):
            if backCnt > 0:
                avgDiff = abs((forthSum // forthCnt) - (backSum // backCnt))
            else:
                avgDiff = abs(forthSum // forthCnt)
            
            if avgDiff < minAvgDiff:
                minIndex, minAvgDiff = i, avgDiff
            
            if i < len(nums) - 1:
                forthSum += nums[i + 1]
                forthCnt += 1
                backSum -= nums[i + 1]
                backCnt -= 1
            
            print()
        
        return minIndex
