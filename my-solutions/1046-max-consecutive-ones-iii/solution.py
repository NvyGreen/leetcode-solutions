class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        maxLen, numFlipped, start, end, n = 0, 0, 0, 0, len(nums)
        while end < n:
            if nums[end] == 0:
                numFlipped += 1
                while numFlipped > k:
                    if nums[start] == 0: numFlipped -= 1
                    start += 1
            maxLen = max(maxLen, end - start + 1)
            end += 1
        return maxLen
