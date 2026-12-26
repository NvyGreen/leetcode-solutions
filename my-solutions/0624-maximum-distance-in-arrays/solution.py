class Solution:
    def maxDistance(self, arrays: list[list[int]]) -> int:
        result, minVal, maxVal = 0, arrays[0][0], arrays[0][-1]
        for i in range(1, len(arrays)):
            arr = arrays[i]
            result = max(
                result,
                abs(arr[-1] - minVal),
                abs(maxVal - arr[0])
            )
            minVal = min(minVal, arr[0])
            maxVal = max(maxVal, arr[-1])
        return result
