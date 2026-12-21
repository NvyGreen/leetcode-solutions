class Solution:
    def smallestRange(self, nums: list[list[int]]) -> list[int]:
        heap = []
        rangeStart, rangeEnd, maxVal = 0, float('inf'), float('-inf')

        for i in range(len(nums)):
            arr = nums[i]
            heapq.heappush(heap, (arr[0], i, 0))
            maxVal = max(maxVal, arr[0])
        
        while len(heap) == len(nums):
            minVal, row, col = heapq.heappop(heap)
            if maxVal - minVal < rangeEnd - rangeStart:
                rangeStart, rangeEnd = minVal, maxVal
            
            if col + 1 < len(nums[row]):
                heapq.heappush(heap, (nums[row][col + 1], row, col + 1))
                maxVal = max(maxVal, nums[row][col + 1])
        
        return [rangeStart, rangeEnd]
