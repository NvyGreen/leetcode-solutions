class Solution:
    def trap(self, height: list[int]) -> int:
        startMax, endMax = 0, 0
        start, end = 0, len(height) - 1
        result = 0

        while start < end:
            startMax = max(startMax, height[start])
            endMax = max(endMax, height[end])

            if startMax < endMax:
                result += startMax - height[start]
                start += 1
            else:
                result += endMax - height[end]
                end -= 1

        return result
